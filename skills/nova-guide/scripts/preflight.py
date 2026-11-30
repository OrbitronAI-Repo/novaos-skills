#!/usr/bin/env python3
"""Read-only readiness check for this skill's supported macOS workstation flow."""
import argparse
import json
import os
import platform
import re
import shutil
import subprocess
import sys


def run(command):
    try:
        result = subprocess.run(command, capture_output=True, text=True, timeout=10)
        return result.returncode, result.stdout
    except (OSError, subprocess.TimeoutExpired):
        return 1, ''


def numeric_version(text):
    match = re.search(r'\b(\d+\.\d+(?:\.\d+)?)\b', text)
    return match.group(1) if match else None


def installed_sdk():
    try:
        from importlib.metadata import PackageNotFoundError, version
        try:
            return version('novaos-agent-sdk')
        except PackageNotFoundError:
            return None
    except ImportError:
        return None


def check(mode):
    result = {'mode': mode, 'support_scope': 'macos-workstation-deployment-only',
              'checks': [], 'manual_checks': [], 'network_checked': False,
              'note': 'Read-only local checks. No installation, login, publication or hosted execution is performed.'}
    checks = result['checks']

    def add(identity, status, required, guidance, version=None):
        row = {'id': identity, 'status': status, 'required': required, 'guidance': guidance}
        if version:
            row['version'] = version
        checks.append(row)

    if platform.system() != 'Darwin':
        add('macos', 'unsupported', True, 'Use a macOS workstation for this skill\'s deployment flow. Other platforms may read the concepts only.')
        result['status'] = 'unsupported_platform'
        return result, 3
    add('macos', 'passed', True, 'The workstation platform is supported; this does not describe the hosted container operating system.')
    py_ok = sys.version_info[:2] >= (3, 12)
    add('python', 'passed' if py_ok else 'missing', True,
        'Use Python 3.12 or later in the intended project environment.', platform.python_version())
    if not py_ok:
        result['status'] = 'blocked'
        return result, 2

    git = shutil.which('git')
    code, text = run([git, '--version']) if git else (1, '')
    add('git', 'passed' if code == 0 else 'missing', True,
        'Install or repair Git, then repeat this check.', numeric_version(text))

    code, text = run([sys.executable, '-m', 'pip', '--version'])
    add('pip', 'passed' if code == 0 else 'missing', True,
        'Make pip available in the selected Python environment before SDK installation.', numeric_version(text))

    sdk = installed_sdk()
    sdk_ok = bool(sdk and re.match(r'^2\.', sdk))
    add('sdk', 'passed' if sdk_ok else ('incompatible' if sdk else 'missing'), mode == 'deploy',
        'Install the reviewed SDK 2.x in this same Python environment; SDK 1.x requires a separate migration.', sdk)

    cli = shutil.which('novaos-cli')
    code, text = run([cli, 'version']) if cli else (1, '')
    add('cli', 'passed' if code == 0 else 'missing', mode == 'deploy',
        'Install a compatible novaos-cli from its public repository and verify its help.', numeric_version(text))

    if mode == 'deploy':
        docker = shutil.which('docker')
        code, text = run([docker, '--version']) if docker else (1, '')
        add('docker-client', 'passed' if code == 0 else 'missing', True,
            'The container publication route needs a Docker client and running local daemon.', numeric_version(text))
        endpoint = ''
        if docker and code == 0:
            if os.environ.get('DOCKER_HOST') and not os.environ.get('DOCKER_CONTEXT'):
                endpoint = os.environ['DOCKER_HOST']
            else:
                context_code, context_text = run([docker, 'context', 'inspect', '--format', '{{json .Endpoints.docker.Host}}'])
                if context_code == 0:
                    try:
                        endpoint = json.loads(context_text)
                    except ValueError:
                        pass
            if isinstance(endpoint, str) and endpoint.startswith('unix://'):
                server_code, server_text = run([docker, 'version', '--format', '{{json .Server.Version}}'])
                add('docker-daemon', 'passed' if server_code == 0 else 'unavailable', True,
                    'Start the local Docker daemon if unavailable; no containers are created.', numeric_version(server_text))
            else:
                add('docker-daemon', 'not_checked', True,
                    'A local Docker endpoint could not be confirmed. Remote builders require a separately authorized check.')
            build_code, build_text = run([docker, 'buildx', 'version'])
            add('buildkit-tools', 'passed' if build_code == 0 else 'missing', True,
                'Verify BuildKit/buildx and the target image architecture before publishing.', numeric_version(build_text))
        else:
            add('docker-daemon', 'not_checked', True, 'Install the Docker client before checking its daemon.')
            add('buildkit-tools', 'not_checked', True, 'Check BuildKit/buildx after Docker is available.')

    result['manual_checks'] = [
        {'id': 'network-and-project-location', 'status': 'not_checked',
         'guidance': 'Confirm access to the approved public package sources and target service, and choose a writable project location. No network or write probe was performed.'},
        {'id': 'target-access', 'status': 'not_checked',
         'guidance': 'Obtain the authorized target entry, organization and publishing or caller access. Do not put those values in this skill.'},
        {'id': 'version-compatibility', 'status': 'not_checked',
         'guidance': 'Confirm the resolved SDK, CLI and hosted platform versions are compatible using current public guidance.'},
        {'id': 'deployment-resources', 'status': 'not_checked',
         'guidance': 'For deployment, verify the approved registry, target architecture, model/tool resources and intended installation separately.'}
    ]
    blocked = any(row['required'] and row['status'] != 'passed' for row in checks)
    result['status'] = 'blocked' if blocked else ('ready_for_setup' if mode == 'setup' else 'local_tools_ready')
    result['next'] = ('Resolve required missing checks and rerun.' if blocked else
                      'Continue with the company/product introduction and setup guide.' if mode == 'setup' else
                      'Complete manual target checks before any authorized deployment; local checks do not prove deployment readiness.')
    return result, 2 if blocked else 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--mode', choices=('setup', 'deploy'), default='setup')
    args = parser.parse_args()
    result, code = check(args.mode)
    print(json.dumps(result, indent=2, ensure_ascii=True))
    return code


if __name__ == '__main__':
    sys.exit(main())
