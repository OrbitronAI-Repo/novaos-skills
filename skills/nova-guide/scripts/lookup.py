#!/usr/bin/env python3
"""Read-only offline lookup for the bundled NovaOS terminology and task routes."""
import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath
import re
import sys

STOP = {'a', 'an', 'and', 'are', 'can', 'do', 'for', 'from', 'how', 'i', 'in',
        'is', 'it', 'me', 'my', 'of', 'on', 'please', 'the', 'to', 'use', 'what', 'with'}


class LookupError(ValueError):
    pass


def safe_file(root, name):
    if not isinstance(name, str) or not re.fullmatch(r'[A-Za-z0-9._/-]+', name):
        raise LookupError('Unsafe index resource path.')
    path = PurePosixPath(name)
    if path.is_absolute() or str(path) != name or any(p.startswith('.') for p in path.parts):
        raise LookupError('Unsafe index resource path.')
    target = root.joinpath(*path.parts)
    cursor = target
    while cursor != root:
        if cursor.is_symlink():
            raise LookupError('Symbolic index resources are not allowed.')
        cursor = cursor.parent
    if root.is_symlink() or not target.is_file() or not target.resolve().is_relative_to(root.resolve()):
        raise LookupError('Index resource is missing or outside the package.')
    return target


def load(root):
    source = safe_file(root, 'references/index.json')
    if source.stat().st_size > 1024 * 1024:
        raise LookupError('Index exceeds the supported size.')
    data = json.loads(source.read_text())
    if not isinstance(data, dict) or type(data.get('schema_version')) is not int or data['schema_version'] != 1:
        raise LookupError('Unsupported knowledge index.')
    rows = data.get('records')
    entries = data.get('source_hashes')
    if not isinstance(rows, list) or not rows or len(rows) > 1000 or not isinstance(entries, list):
        raise LookupError('Invalid knowledge inventory.')
    if not entries or len(entries) > 1000:
        raise LookupError('Missing knowledge source integrity information.')
    hashes = {}
    for entry in entries:
        if not isinstance(entry, dict) or not isinstance(entry.get('path'), str):
            raise LookupError('Invalid source inventory.')
        name, expected = entry['path'], entry.get('sha256')
        if name in hashes:
            raise LookupError('Duplicate source inventory entry.')
        hashes[name] = expected
        if not isinstance(expected, str) or not re.fullmatch('[0-9a-f]{64}', expected):
            raise LookupError('Invalid source hash.')
        if hashlib.sha256(safe_file(root, name).read_bytes()).hexdigest() != expected:
            raise LookupError('Knowledge index is stale; restore or update the complete package.')
    identities = set()
    for row in rows:
        if not isinstance(row, dict) or row.get('kind') not in ('term', 'task', 'document'):
            raise LookupError('Invalid knowledge record.')
        if not isinstance(row.get('id'), str) or row['id'] in identities:
            raise LookupError('Invalid or duplicate knowledge identity.')
        identities.add(row['id'])
        if not all(isinstance(row.get(k), str) for k in ('title', 'summary')):
            raise LookupError('Invalid knowledge text.')
        if not isinstance(row.get('aliases'), list) or not all(isinstance(x, str) for x in row['aliases']):
            raise LookupError('Invalid knowledge aliases.')
        if not isinstance(row.get('read'), list) or not row['read']:
            raise LookupError('Missing knowledge reference.')
        for name in row['read']:
            safe_file(root, name)
            if name not in hashes:
                raise LookupError('Knowledge reference is not covered by source integrity information.')
    return data


def tokens(value):
    return set(re.findall('[a-z0-9]+', value.lower())) - STOP


def rank(query, row):
    wanted = tokens(query)
    if not wanted:
        return 0
    title = tokens(row['title'])
    aliases = tokens(' '.join(row['aliases']))
    identity = tokens(row['id'])
    summary = tokens(row['summary'])
    matched = wanted & (title | aliases | identity | summary)
    if not matched:
        return 0
    coverage = len(matched) / len(wanted)
    if coverage < 0.5:
        return 0
    exact = query.strip().lower() in [row['title'].lower(), row['id'].lower(), *[s.lower() for s in row['aliases']]]
    score = (len(wanted & title) * 8 + len(wanted & aliases) * 6 + len(wanted & identity) * 5
             + len(wanted & summary)) * coverage
    return round(score + (100 if exact else 0), 3)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('query', nargs='?')
    parser.add_argument('--id', dest='record_id')
    parser.add_argument('--kind', choices=('term', 'task', 'document'))
    parser.add_argument('--limit', type=int, default=5)
    parser.add_argument('--sdk-major', type=int, default=2)
    args = parser.parse_args()
    if bool(args.query) == bool(args.record_id) or not 1 <= args.limit <= 20:
        print(json.dumps({'status': 'refused', 'error': 'Supply one query or --id, with --limit between 1 and 20.'}))
        return 2
    try:
        # Preserve the path until symbolic-link checks; never resolve an untrusted index path first.
        root = Path(__file__).absolute().parents[1]
        data = load(root)
        result = {'query': args.query or args.record_id, 'package_version': data['package_version'],
                  'freshness': 'offline_snapshot_not_checked_online',
                  'deployment_support': data.get('deployment_support', {}), 'matches': []}
        if args.sdk_major != 2:
            result.update(status='incompatible', note='This package targets SDK 2.x/A2A. Consult the separate migration and compatibility guide.')
            print(json.dumps(result, indent=2))
            return 0
        for row in data['records']:
            if args.kind and row['kind'] != args.kind:
                continue
            score = (100 if row['id'] == args.record_id else 0) if args.record_id else rank(args.query, row)
            if score:
                result['matches'].append(dict(row, score=score))
        result['matches'].sort(key=lambda r: (-r['score'], r['id']))
        result['matches'] = result['matches'][:args.limit]
        result['status'] = 'matches' if result['matches'] else 'no_match'
        result['note'] = 'Read the selected references before acting. Lookup does not authorize execution or verify live compatibility.'
        print(json.dumps(result, indent=2, ensure_ascii=True))
        return 0
    except (LookupError, OSError, ValueError, KeyError, TypeError):
        # Do not expose local paths or malformed source contents in error output.
        print(json.dumps({'status': 'refused', 'error': 'Invalid, stale or unsafe knowledge index. Restore or update the complete package.'}))
        return 2


if __name__ == '__main__':
    sys.exit(main())
