import json
import subprocess
import sys
import unittest
from pathlib import Path


class Portable(unittest.TestCase):
    def call(self, text, *args):
        return subprocess.run([sys.executable, '-B', '-S', str(Path(__file__).with_name('review_cli.py')), *args],
                              input=text, text=True, capture_output=True, env={}, timeout=5)

    def test_replay(self):
        req = dict(version='review.compare/v1', review_base='a'*40, review_head='b'*40,
                   current_base='a'*40, current_head='b'*40)
        for value, expected in [('b'*40, 'match'), ('c'*40, 'stale'), (None, 'unknown')]:
            req['current_head'] = value
            p = self.call(json.dumps(req))
            self.assertEqual(p.returncode, 0, p.stderr)
            self.assertEqual(json.loads(p.stdout), dict(version=req['version'], result=expected))

    def test_invalid_envelope(self):
        for text in ('private', '{"version":"private"}'):
            p = self.call(text)
            self.assertEqual(p.returncode, 2)
            self.assertEqual(json.loads(p.stdout), {'error': 'invalid_request'})
            self.assertNotIn('private', p.stderr + p.stdout)

    def test_describe(self):
        p = self.call('', '--describe')
        self.assertEqual(p.returncode, 0)
        data = json.loads(p.stdout)
        self.assertEqual(data['version'], 'review.compare/v1')
        self.assertEqual(data['permissions'], [])
        self.assertEqual(data['execution'], 'local')
        self.assertEqual(data['state'], 'none')
        self.assertEqual(data['request']['required'], ['version', *data['inputs']])
        self.assertFalse(data['request']['additionalProperties'])
        self.assertEqual(data['responses']['0'], {'version': data['version'],
                                                  'result': ['match', 'stale', 'unknown']})
        self.assertEqual(data['responses']['2'], {'error': 'invalid_request'})

    def test_ambiguous_head_cannot_match(self):
        req = dict(version='review.compare/v1', review_base='a'*40, review_head='b'*40,
                   current_base='a'*40, current_head='b'*40)
        text = '{"current_head":"' + 'c'*40 + '",' + json.dumps(req)[1:]
        p = self.call(text)
        self.assertEqual(p.returncode, 2)
        self.assertEqual(json.loads(p.stdout), {'error': 'invalid_request'})
