"""Mechanical proof of the Open/Closed claim.

Fails if any file that existed when the baseline was recorded has been edited
or deleted. New files are allowed (that is what 'open for extension' means)."""
import hashlib
import json
import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
BASELINE = json.loads((ROOT / "tests" / "baseline.json").read_text())


class OpenClosedTest(unittest.TestCase):
    def test_existing_files_untouched(self):
        changed = []
        for rel, expected in BASELINE.items():
            path = ROOT / rel
            if not path.exists():
                changed.append(f"{rel} (deleted)")
            elif hashlib.sha256(path.read_bytes()).hexdigest() != expected:
                changed.append(f"{rel} (modified)")
        self.assertEqual(changed, [], f"Existing files were changed: {changed}")


if __name__ == "__main__":
    unittest.main()
