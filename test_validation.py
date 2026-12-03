"""Portable runner and failure handling, using simulated children only."""
import contextlib
import io
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch, Mock
import validate


class ValidationGates(unittest.TestCase):
    def run_mocked(self, child_exit=0, probe=None):
        with tempfile.TemporaryDirectory() as temp:
            output = Path(temp) / 'receipt.json'
            plans = [('first', ['python3', '-c', 'pass'], 0, 'test'),
                     ('second', ['python3', '-c', 'pass'], 0, 'test')]
            read_text = Path.read_text
            def read(path, *args, **kwargs):
                if str(path) == '/proc/meminfo':
                    if probe == 'absent':
                        raise FileNotFoundError('Platform has no memory status file')
                    return 'MemAvailable: 7864320 kB\n'
                return read_text(path, *args, **kwargs)
            with patch.object(validate, 'commands', return_value=iter(plans)), \
                 patch.object(validate.subprocess, 'run', return_value=Mock(returncode=child_exit, stdout='', stderr='')) as child, \
                 patch.dict(validate.os.environ, {'TMPDIR': temp}), \
                 patch.object(Path, 'read_text', autospec=True, side_effect=read) as reads, \
                 contextlib.redirect_stdout(io.StringIO()):
                try:
                    code = validate.main(['--out', str(output)])
                except FileNotFoundError:
                    self.fail('Runner requested an unavailable platform status file')
                self.assertFalse(any(str(call.args[0]) == '/proc/meminfo' for call in reads.call_args_list))
                receipt = json.loads(output.read_text())
            return code, child.call_count, receipt

    def test_platform_without_proc_runs_all_checks(self):
        code, count, receipt = self.run_mocked(probe='absent')
        self.assertEqual((0, 2, 'PASS'), (code, count, receipt['status']))

    def test_limited_memory_does_not_skip_checks(self):
        code, count, receipt = self.run_mocked(probe='limited')
        self.assertEqual((0, 2, 'PASS'), (code, count, receipt['status']))

    def test_mutant_failed_check_never_reports_pass(self):
        code, count, receipt = self.run_mocked(child_exit=1)
        self.assertEqual((1, 1, 'FAIL'), (code, count, receipt['status']))
        self.assertEqual(['second'], receipt['remaining'])

    def test_mutant_empty_discovery_never_reports_pass(self):
        with tempfile.TemporaryDirectory() as temp, patch.object(validate, 'commands', return_value=iter([])), contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(1, validate.main(['--out', str(Path(temp) / 'receipt.json')]))

    def test_success_receipt_completes_every_check(self):
        code, count, receipt = self.run_mocked()
        self.assertEqual((0, 2, 'PASS'), (code, count, receipt['status']))
        self.assertEqual([], receipt['remaining'])
        self.assertEqual(['first', 'second'], [row['name'] for row in receipt['completed']])
