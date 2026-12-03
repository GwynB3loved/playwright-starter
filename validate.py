#!/usr/bin/env python3
"""Serial Python verification. Never executes workflow, shell fixture, or browser code."""
import argparse
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parent
def test_ids(suite):
    for item in suite:
        if isinstance(item, unittest.TestSuite):
            yield from test_ids(item)
        else:
            yield item.id()


def commands():
    suite = unittest.defaultTestLoader.discover(str(ROOT), pattern='test_*.py', top_level_dir=str(ROOT))
    for name in test_ids(suite):
        yield name, [sys.executable, '-m', 'unittest', name, '-v'], 0, 'test'
    for mutant in ('NO-PROC', 'LOW-MEM', 'FALSE-PASS', 'EMPTY-PASS', 'STALE-REMAINDER'):
        yield mutant, [sys.executable, 'validation_probe.py', mutant], 0, 'source-mutation'
    if (ROOT / 'ciaudit').is_dir():
        from ciaudit.rules import RULES
        from tests.regression_probe import MUTANTS
        for rule in sorted(RULES):
            yield 'disable-' + rule, [sys.executable, '-m', 'tests.mutation_probe', rule], 0, 'source-mutation'
        for mutant in MUTANTS:
            yield mutant, [sys.executable, '-m', 'tests.regression_probe', mutant], 0, 'source-mutation'
        yield 'separator-reproductions', [sys.executable, '-m', 'tests.regression_repro'], 0, 'cli'
        yield 'hardened-templates', [sys.executable, '-m', 'ciaudit', 'templates', '--json'], 0, 'cli'
        yield 'vulnerable-fixtures', [sys.executable, '-m', 'ciaudit', 'fixtures/vulnerable', '--json'], 1, 'cli'
        yield 'release-builder', [sys.executable, 'examples/build_release.py', '--check'], 0, 'cli'


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', type=Path, default=ROOT / 'verification.json')
    args = parser.parse_args(argv)
    destination = args.out.resolve()
    destination.parent.mkdir(parents=True, exist_ok=True)
    plans = list(commands())
    if not plans:
        print('No tests discovered; refusing an empty pass.')
        return 1
    receipt = {'status': 'IN_PROGRESS', 'serial': True, 'timeout_seconds': 600,
               'completed': [], 'remaining': [p[0] for p in plans]}
    def save():
        destination.write_text(json.dumps(receipt, indent=2) + '\n')
    save()
    env = os.environ.copy()
    env['PYTHONDONTWRITEBYTECODE'] = '1'
    env.pop('PYTHONPATH', None)
    scratch_parent = Path(env.get('TMPDIR', tempfile.gettempdir()))
    scratch_parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='validation-', dir=scratch_parent) as scratch:
        env['TMPDIR'] = scratch
        for name, command, expected, kind in plans:
            result = subprocess.run(command, cwd=ROOT, env=env, capture_output=True,
                                    text=True, timeout=600)
            # Receipts never record absolute paths or environment values.
            log = result.stdout + result.stderr
            for path in (scratch, str(ROOT), str(destination.parent)):
                log = log.replace(path, '<local>')
            # unittest traceback paths can contain the enclosing workspace.
            import re
            log = re.sub(r'/(?:home|Users)/[^\s"\n]+', '<local>', log)
            entry = {'name': name, 'kind': kind, 'command': ' '.join(command),
                     'exit': result.returncode,
                     'expected_exit': expected, 'output': log}
            receipt['completed'].append(entry)
            receipt['remaining'].pop(0)
            save()
            if result.returncode != expected:
                receipt['status'] = 'FAIL'
                save()
                print('FAIL: ' + name, flush=True)
                return 1
        receipt['status'] = 'PASS'
        save()
    print(f'PASS: {len(plans)} serial checks; receipt written.', flush=True)
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
