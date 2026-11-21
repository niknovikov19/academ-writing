"""Preserve relocation identities for the 2026-11-16 cleanup; not an active tool."""
from pathlib import Path
import hashlib
import sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / 'tools'))
from records import read_json, write_json

MOVES = ['tests/runs', 'tests/cases', 'tests/preparations',
         'docs/stage-2-assessment-correction.md', 'plans/next-steps.md']
SNAPSHOTS = ['README.md', 'tests/README.md', 'plans/minimal-prototype.md',
             'docs/main-evaluator-validator-contract.md', 'instructions/main-agent.md',
             'instructions/README.md', 'templates/README.md', 'materials/README.md']

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

if sys.argv[1] == 'before':
    rows = []
    for rel in MOVES + SNAPSHOTS:
        source = ROOT / rel
        assert source.exists(), rel
        assert not (HERE / rel).exists(), rel
        files = [source] if source.is_file() else sorted(p for p in source.rglob('*') if p.is_file())
        for path in files:
            name = path.relative_to(ROOT).as_posix()
            rows.append(dict(source=name, destination=(HERE / name).relative_to(ROOT).as_posix(),
                             sha256_raw=digest(path), action='move' if rel in MOVES else 'preserve_before_rewrite'))
    retained = [p for folder in ('tools', 'materials') for p in (ROOT / folder).rglob('*')
                if p.is_file() and '__pycache__' not in p.parts and p != ROOT / 'materials/README.md']
    retained += list((ROOT / 'tests').glob('test_*.py')) + list((ROOT / 'templates').glob('*.json'))
    write_json(HERE / 'manifest.json', dict(moves=MOVES, snapshots=SNAPSHOTS, files=rows,
        retained=[dict(path=p.relative_to(ROOT).as_posix(), sha256_raw=digest(p)) for p in retained]))
    print('Preflight: %d files to move or preserve; %d functional/material files pinned.' % (len(rows), len(retained)))
elif sys.argv[1] == 'after':
    manifest = read_json(HERE / 'manifest.json')
    changed = [r['source'] for r in manifest['files'] if not (ROOT / r['destination']).is_file()
               or digest(ROOT / r['destination']) != r['sha256_raw']]
    retained_changed = [r['path'] for r in manifest['retained'] if not (ROOT / r['path']).is_file()
                        or digest(ROOT / r['path']) != r['sha256_raw']]
    remaining = [rel for rel in MOVES if (ROOT / rel).exists()]
    write_json(HERE / 'verification.json', dict(files_checked=len(manifest['files']), changed=changed,
        retained_checked=len(manifest['retained']), retained_changed=retained_changed,
        old_move_paths_remaining=remaining))
    assert not changed and not retained_changed and not remaining, (changed, retained_changed, remaining)
    print('Verified: archived files byte-identical; functional code, tests, JSON templates and manuscript fixture unchanged.')
