"""Kill one named runner source mutant with its behavioural regression check."""
import argparse
import contextlib
import io
from pathlib import Path
import unittest
from unittest.mock import patch
import validate
from test_validation import ValidationGates

MUTANTS = {
    'NO-PROC': ("            result = subprocess.run(command,", "            Path('/proc/meminfo').read_text()\n            result = subprocess.run(command,", 'test_platform_without_proc_runs_all_checks'),
    'LOW-MEM': ("            result = subprocess.run(command,", "            if int(Path('/proc/meminfo').read_text().split()[1]) < 8 * 1024**2:\n                return 3\n            result = subprocess.run(command,", 'test_limited_memory_does_not_skip_checks'),
    'FALSE-PASS': ('if result.returncode != expected:', 'if False:', 'test_mutant_failed_check_never_reports_pass'),
    'EMPTY-PASS': ("print('No tests discovered; refusing an empty pass.')\n        return 1", "print('No tests discovered; refusing an empty pass.')\n        return 0", 'test_mutant_empty_discovery_never_reports_pass'),
    'STALE-REMAINDER': ("receipt['remaining'].pop(0)", 'pass', 'test_success_receipt_completes_every_check'),
}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('mutant', choices=sorted(MUTANTS))
    args = parser.parse_args(argv)
    old, new, method = MUTANTS[args.mutant]
    source = Path(validate.__file__).read_text()
    if source.count(old) != 1:
        print(args.mutant + ': INVALID mutation anchor')
        return 2
    with patch.dict(validate.__dict__):
        exec(compile(source.replace(old, new, 1), '<runner-mutant>', 'exec'), validate.__dict__)
        result = unittest.TextTestRunner(stream=io.StringIO()).run(unittest.TestSuite([ValidationGates(method)]))
    killed = result.testsRun == 1 and len(result.failures) == 1 and not result.errors
    print(args.mutant + (': KILLED' if killed else ': SURVIVED'))
    return 0 if killed else 1


if __name__ == '__main__':
    raise SystemExit(main())
