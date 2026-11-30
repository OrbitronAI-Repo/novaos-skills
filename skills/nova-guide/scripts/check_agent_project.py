#!/usr/bin/env python3
"""Check a local declaration; never import or execute project code.

Local checks do not establish runtime behavior, permission, schema provenance or release readiness.
"""
from __future__ import annotations
import argparse
import ast
import hashlib
import json
from pathlib import Path
import sys

LIMIT = 2 * 1024 * 1024
STAGES = ('design', 'local-trial', 'hosted-run', 'publish')


def read_bytes(path):
    with path.open('rb') as stream:
        data = stream.read(LIMIT + 1)
    if len(data) > LIMIT:
        raise ValueError('file too large')
    return data


def read_json(path):
    data = read_bytes(path)
    return json.loads(data), hashlib.sha256(data).hexdigest()


def forbidden_refs(value):
    if isinstance(value, dict):
        return any(k in ('$ref', '$dynamicRef', '$recursiveRef') or forbidden_refs(v)
                   for k, v in value.items())
    if isinstance(value, list):
        return any(forbidden_refs(v) for v in value)
    return False


def sdk_symbols(tree):
    imports, builders = set(), set()
    for node in ast.walk(tree):
        if isinstance(node, ast.ImportFrom) and node.module == 'novaos_client_sdk':
            imports.update(a.name for a in node.names if a.asname in (None, a.name))
        if isinstance(node, ast.Assign) and isinstance(node.value, ast.Call):
            func = node.value.func
            if isinstance(func, ast.Name) and func.id == 'AgentBuilder':
                builders.update(t.id for t in node.targets if isinstance(t, ast.Name))
    return imports, builders


def skill_name(decorator, selected_builder):
    if (isinstance(decorator, ast.Call) and isinstance(decorator.func, ast.Attribute)
        and decorator.func.attr == 'skill' and isinstance(decorator.func.value, ast.Name)
        and decorator.func.value.id == selected_builder and decorator.args
        and isinstance(decorator.args[0], ast.Constant) and isinstance(decorator.args[0].value, str)):
        return decorator.args[0].value
    return None


def endpoint_mount(node, selected_builder):
    if not isinstance(node, ast.Call) or len(node.args) != 1 or not isinstance(node.func, ast.Call):
        return False
    outer, endpoint = node.func, node.args[0]
    return (isinstance(outer.func, ast.Attribute) and outer.func.attr == 'post'
            and len(outer.args) == 1 and isinstance(outer.args[0], ast.Name)
            and outer.args[0].id == 'A2A_JSONRPC_PATH' and isinstance(endpoint, ast.Call)
            and isinstance(endpoint.func, ast.Attribute) and endpoint.func.attr == 'asgi_endpoint'
            and isinstance(endpoint.func.value, ast.Name) and endpoint.func.value.id == selected_builder)


def source_evidence(path, selected_builder=None):
    """Recognize the documented SDK example shape, without executing it."""
    tree = ast.parse(read_bytes(path))
    imports, builders = sdk_symbols(tree)
    if selected_builder is None and len(builders) == 1:
        selected_builder = next(iter(builders))
    registered = set()
    mounted = False
    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            for decorator in node.decorator_list:
                name = skill_name(decorator, selected_builder)
                if name is not None:
                    registered.add(name)
        if endpoint_mount(node, selected_builder):
            mounted = True
    return {'sdk_import': {'AgentBuilder', 'A2A_JSONRPC_PATH'} <= imports,
            'builder_call': selected_builder in builders, 'skill_registration': bool(registered),
            'a2a_endpoint_mount': mounted}, registered, builders


def load_manifest(manifest, result, issue, passed):
    data = None
    try:
        data, digest = read_json(manifest)
        if not isinstance(data, dict):
            raise ValueError()
        result['manifest_sha256'] = digest
        passed('MANIFEST_JSON', 'A JSON object was read; values are omitted.')
    except (OSError, ValueError, TypeError, RecursionError):
        issue('MANIFEST_JSON', 'Manifest missing, unreadable, oversized or invalid JSON object.', 'Provide a valid manifest and retry.')
    return data


def check_declaration(data, issue, passed):
    if data is not None:
        if data.get('protocol') != 'A2A':
            issue('A2A_REQUIRED', 'The protocol must be exactly A2A.', 'Correct the declaration and implementation together.')
        else:
            passed('A2A_REQUIRED', 'A2A declared; runtime behavior remains unverified.')
        if not isinstance(data.get('name'), str) or not data['name'].strip():
            issue('NAME_REQUIRED', 'The project declaration needs a name.', 'Add a project name.')
        else:
            passed('NAME_REQUIRED', 'A name is present.')


def check_hosted_fields(data, stage, issue):
    if data is not None and stage in ('hosted-run', 'publish'):
        for field in ('publisher', 'base_image'):
            value = data.get(field)
            if not isinstance(value, str) or not value.strip() or value.strip().lower().startswith(('your-', 'your_', '<', 'replace-', 'todo')):
                issue('HOSTED_FIELD_' + field.upper(), 'A hosted declaration is missing or contains a placeholder.', 'Confirm the authorized publisher and supported base image for the target.')


def check_module(project, source, module, builders, issue):
    if module is None:
        return
    try:
        relative = source.resolve().relative_to(project.resolve()).with_suffix('')
        expected_module = '.'.join(relative.parts)
    except ValueError:
        expected_module = None
    if not isinstance(module, str) or ':' not in module or module.split(':', 1)[0] != expected_module or module.split(':', 1)[1] not in builders:
        issue('DECLARED_MODULE', 'The declared Agent module does not match the selected source within the project.', 'Select the matching source and project or correct the declaration.')


def check_skills(declared, registered, evidence, issue):
    if declared is None:
        return
    if not isinstance(declared, list) or any(not isinstance(x, dict) or not isinstance(x.get('name'), str) or not x['name'] for x in declared):
        evidence['declared_skills'] = False
    else:
        evidence['declared_skills'] = {x['name'] for x in declared} == registered
    if evidence['declared_skills'] is False:
        issue('DECLARED_SKILLS', 'Declared skill names do not match statically registered names.', 'Review the manifest and source together.')


def inspect_source(project, source, data, result, issue, passed):
    module = data.get('agent_module') if data else None
    selected = module.split(':', 1)[1] if isinstance(module, str) and ':' in module else None
    evidence, registered, builders = source_evidence(source, selected)
    result['source_sha256'] = hashlib.sha256(read_bytes(source)).hexdigest()
    check_module(project, source, module, builders, issue)
    declared = data.get('skills') if data else None
    result['source_evidence'] = evidence
    check_skills(declared, registered, evidence, issue)
    if all(evidence.values()):
        passed('SOURCE_EVIDENCE', 'Documented SDK symbols and calls found by AST; consistency and runtime are not established.')
    else:
        issue('SOURCE_EVIDENCE', 'The documented SDK A2A source pattern was not found.', 'Review the implementation; this limited checker may not recognize alternative valid patterns.')


def check_source(project, source, data, stage, result, issue, passed):
    if stage == 'design':
        return
    if source is None:
        result['checks'].append({'rule': 'SOURCE_EVIDENCE', 'status': 'NOT_TESTED', 'detail': 'Supply --source for static examination.'})
        return
    try:
        inspect_source(project, source, data, result, issue, passed)
    except (OSError, ValueError, SyntaxError, RecursionError, MemoryError):
        issue('SOURCE_EVIDENCE', 'Source could not be parsed safely.', 'Provide a readable Python source file and retry.')


def check_schema(schema, data, result, issue, passed):
    if schema is None or data is None:
        result['checks'].append({'rule': 'OFFICIAL_SCHEMA', 'status': 'NOT_TESTED', 'detail': 'Supply a trusted self-contained local schema for schema validation.'})
        return
    try:
        schema_data, digest = read_json(schema)
        if not isinstance(schema_data, dict) or forbidden_refs(schema_data):
            raise ValueError()
        # Never resolve references, even local ones. Trusted caller supplies a self-contained schema.
        dialect = schema_data.get('$schema')
        allowed = (None, 'https://json-schema.org/draft/2020-12/schema', 'http://json-schema.org/draft-07/schema#')
        if dialect not in allowed:
            raise ValueError()
        import jsonschema
        validator = jsonschema.Draft7Validator if dialect == allowed[2] else jsonschema.Draft202012Validator
        validator.check_schema(schema_data)
        errors = list(validator(schema_data).iter_errors(data))
        result['schema_sha256'] = digest
        if errors:
            result['official_schema'] = 'FAIL'
            issue('OFFICIAL_SCHEMA', 'The supplied schema rejected the manifest; values are omitted.', 'Inspect the trusted schema and manifest locally.')
        else:
            result['official_schema'] = 'PASS'
            passed('OFFICIAL_SCHEMA', 'Validated against the caller-supplied schema; provenance and target applicability remain unverified.')
    except ImportError:
        result['official_schema'] = 'NOT_TESTED'
        result['checks'].append({'rule': 'JSONSCHEMA_MISSING', 'status': 'NOT_TESTED', 'detail': 'The selected Python environment lacks jsonschema. Install the documented optional dependency in that environment, then repeat the same schema check.'})
    except Exception:
        result['official_schema'] = 'NOT_TESTED'
        result['checks'].append({'rule': 'OFFICIAL_SCHEMA', 'status': 'NOT_TESTED', 'detail': 'Schema unavailable, invalid, contains references, or validation failed; no external resolution attempted.'})


def check(project, manifest, schema, source, stage):
    try:
        snapshot, _ = read_json(Path(__file__).resolve().parent.parent / 'snapshot.json')
        version = snapshot['skill_version']
        if not isinstance(version, str) or not version:
            raise ValueError()
    except (OSError, ValueError, KeyError, TypeError):
        version = 'UNKNOWN'
    result = {'format_version': '1.0', 'skill_version': version, 'stage': stage,
              'required_protocol': 'A2A', 'checks': [], 'findings': [],
              'official_schema': 'NOT_TESTED', 'agent_execution': 'NOT_TESTED',
              'hosted_readiness': 'NOT_TESTED', 'publication': 'NOT_TESTED',
              'business_acceptance': 'NOT_TESTED',
              'scope': 'Static evidence only; runtime, schema provenance, permissions and business behavior are not verified.'}
    def issue(rule, message, action):
        location = {'A2A_REQUIRED': '/protocol', 'NAME_REQUIRED': '/name', 'HOSTED_FIELD_PUBLISHER': '/publisher', 'HOSTED_FIELD_BASE_IMAGE': '/base_image', 'MANIFEST_JSON': '', 'DECLARED_MODULE': '/agent_module', 'DECLARED_SKILLS': '/skills'}.get(rule, '')
        result['findings'].append({'rule': rule, 'file': 'source' if rule == 'SOURCE_EVIDENCE' else 'manifest', 'json_pointer': location, 'stage': stage, 'message': message, 'next_action': action})
        result['checks'].append({'rule': rule, 'status': 'FAIL'})
    def passed(rule, detail):
        result['checks'].append({'rule': rule, 'status': 'PASS', 'detail': detail})
    if version == 'UNKNOWN':
        result['checks'].append({'rule': 'PACKAGE_VERSION', 'status': 'NOT_TESTED'})
    data = load_manifest(manifest, result, issue, passed)
    check_declaration(data, issue, passed)
    check_hosted_fields(data, stage, issue)
    check_source(project, source, data, stage, result, issue, passed)
    check_schema(schema, data, result, issue, passed)
    incomplete = version == 'UNKNOWN' or (stage != 'design' and source is None) or (stage in ('hosted-run', 'publish') and result['official_schema'] != 'PASS') or (schema is not None and result['official_schema'] == 'NOT_TESTED')
    if result['findings']:
        result['status'], result['exit_code'] = 'NEEDS_FIXES', 2
    elif incomplete:
        result['status'], result['exit_code'] = 'INCOMPLETE', 1
    else:
        result['status'], result['exit_code'] = 'LOCAL_CHECKS_PASS', 0
    result['allowed_next_action'] = ('Continue local design or trial only; perform runtime and target-specific verification separately.' if result['status'] == 'LOCAL_CHECKS_PASS' else 'Resolve findings or unavailable evidence, then repeat the check.')
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--project', type=Path, required=True)
    parser.add_argument('--manifest', type=Path)
    parser.add_argument('--source', type=Path)
    parser.add_argument('--schema', type=Path, help='Caller-supplied trusted, self-contained local JSON Schema; no references supported')
    parser.add_argument('--stage', choices=STAGES, required=True)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    result = check(args.project, args.manifest or args.project / 'manifest.json', args.schema, args.source, args.stage)
    try:
        # Do not create parent directories or follow existing files; preserve every prior report.
        with args.output.open('x', encoding='utf-8') as stream:
            json.dump(result, stream, indent=2)
            stream.write('\n')
    except OSError:
        print('Could not create a new report; choose an unused output in an existing directory.', file=sys.stderr)
        return 1
    print(json.dumps({'status': result['status'], 'finding_count': len(result['findings']), 'official_schema': result['official_schema']}))
    return result['exit_code']


if __name__ == '__main__':
    sys.exit(main())
