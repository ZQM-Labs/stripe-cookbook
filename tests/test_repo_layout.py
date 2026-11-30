"""Validate repository layout claims made in README.md."""

from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]


class RepoLayoutTest(unittest.TestCase):
    def test_readme_and_license_present(self):
        for name in ("README.md", "LICENSE"):
            with self.subTest(name=name):
                self.assertTrue((ROOT / name).is_file(), f"missing {name}")

    def test_license_is_full_mit(self):
        text = (ROOT / "LICENSE").read_text(encoding="utf-8")
        self.assertIn("Permission is hereby granted, free of charge", text)
        self.assertIn("THE SOFTWARE IS PROVIDED", text)

    def test_documented_examples_exist(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        links = re.findall(r"\]\((examples/[^)#]+)", readme)
        if not links:
            links = re.findall(r"`(examples/[^`]+)`", readme)
        for rel in links:
            with self.subTest(path=rel):
                self.assertTrue((ROOT / rel).exists(), f"README references missing path: {rel}")


if __name__ == "__main__":
    unittest.main()
