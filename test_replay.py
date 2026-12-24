"""Replay synthetic wire messages against the CLI or an explicit local adapter."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parent
CLI = [sys.executable, '-B', '-S', str(ROOT / 'review_cli.py')]


class Replay(unittest.TestCase):
    command = CLI

    def test_wire_contract(self):
        cases = json.loads((ROOT / 'review_cases.json').read_text(encoding='utf-8'))
        self.assertTrue(cases)
        for case in cases + cases[::-1]:
            with self.subTest(case=case['name']), tempfile.TemporaryDirectory() as cwd:
                p = subprocess.run(self.command, input=case['stdin'].encode(),
                                   capture_output=True, timeout=5, cwd=cwd, env={})
                self.assertEqual(p.returncode, case['exit'])
                self.assertFalse(p.stderr, 'unexpected diagnostics')
                self.assertEqual(json.loads(p.stdout), case['stdout'])
                self.assertFalse(any(Path(cwd).iterdir()), 'unexpected state')


if __name__ == '__main__':
    if len(sys.argv) > 1:
        if sys.argv[1] != '--' or len(sys.argv) < 3 or not Path(sys.argv[2]).is_absolute():
            sys.exit('usage: test_replay.py [-- /absolute/adapter [args...]]')
        Replay.command = sys.argv[2:]
    unittest.main(argv=sys.argv[:1])
