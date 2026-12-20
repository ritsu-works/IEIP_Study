"""Check the six recorded outputs, the quiz and local Markdown links."""

from pathlib import Path
import re
import subprocess
import sys
import unittest

from study import CASES, execute

ROOT = Path(__file__).resolve().parents[1]


class StudyTests(unittest.TestCase):
    def test_outputs(self):
        for number, (filename, expected) in CASES.items():
            with self.subTest(file=filename):
                self.assertEqual(execute(number), expected)

    def test_quiz_uses_actual_output_and_keeps_the_selected_order(self):
        result = subprocess.run(
            [sys.executable, str(ROOT / "study.py"), "--quiz", "11", "9", "14"],
            input="0A8A6A4A2A\n200,3,1\nveDamuH\n",
            text=True, capture_output=True, check=True, cwd=ROOT / "tests",
        )
        self.assertIn("Review | 9A7A5A3A1A", result.stdout)
        self.assertIn("Correct | 200, 3, 1", result.stdout)
        self.assertIn("Score: 2/3", result.stdout)

    def test_relative_links_and_korean_sections(self):
        for page in [*ROOT.glob("README*.md"), *ROOT.glob("review/*.md")]:
            source = page.read_text(encoding="utf-8")
            for href in re.findall(r"\]\(([^)]+)\)", source):
                if href.startswith("https://"):
                    continue
                with self.subTest(page=page.name, link=href):
                    path, _, fragment = href.partition("#")
                    target = page.parent / path
                    self.assertTrue(target.exists(), target)
                    if fragment:
                        self.assertIn("## " + fragment, target.read_text(encoding="utf-8"))
