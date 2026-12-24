import unittest

from review_guard import compare

A, B, C = (letter * 40 for letter in 'abc')


class ReviewGuardTest(unittest.TestCase):
    def test_same(self):
        self.assertEqual(compare(A, B, A, B), 'match')

    def test_head_changed(self):
        self.assertEqual(compare(A, B, A, C), 'stale')

    def test_base_changed(self):
        self.assertEqual(compare(A, B, C, B), 'stale')

    def test_case(self):
        self.assertEqual(compare(A, B, A.upper(), B.upper()), 'match')

    def test_unknown(self):
        for invalid in (None, 'abc', 'g' * 40, '0' * 40):
            for index in range(4):
                with self.subTest(value=invalid, index=index):
                    pins = [A, B, A, B]
                    pins[index] = invalid
                    self.assertEqual(compare(*pins), 'unknown')
