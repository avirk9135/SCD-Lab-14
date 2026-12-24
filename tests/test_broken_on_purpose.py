"""Deliberately failing tests, to produce a real log for Lab 14."""
import os
import unittest


class BrokenOnPurpose(unittest.TestCase):
    def test_wrong_assertion(self):
        self.assertEqual(2 + 2, 5)

    def test_needs_a_local_setting(self):
        self.assertIn("@", os.environ["CAMPUS_SENDER"])


if __name__ == "__main__":
    unittest.main()
