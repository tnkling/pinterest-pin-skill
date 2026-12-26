import json
from pathlib import Path
import subprocess
import sys
import unittest

from scripts.check import check


class PinReview(unittest.TestCase):
    def test_editorial_targets(self):
        for key, size in (("title", 100), ("description", 500)):
            self.assertFalse(check({key: "é" * size})["notes"])
            report = check({key: "é" * (size + 1)})
            self.assertTrue(report["notes"])
            self.assertFalse(report["errors"])

    def test_alt_text(self):
        self.assertFalse(check({"alt_text": "字" * 500})["errors"])
        self.assertTrue(check({"alt_text": "字" * 501})["errors"])

    def test_topics(self):
        names = [str(i) for i in range(10)]
        self.assertFalse(check({"topics": names})["errors"])
        for bad in ("food", [""], [None], names + ["extra"]):
            self.assertTrue(check({"topics": bad})["errors"])
        self.assertTrue(check({"topics": ["Meal prep", "Meal PREP"]})["notes"])

    def test_distinct_copy_same_destination(self):
        common = dict(url="https://example.org/item?utm_source=pinterest", board="Food")
        self.assertFalse(check([dict(common, title="Weekly menu"),
                                dict(common, title="Grocery list")])["notes"])
        self.assertTrue(check([{"title": "Weekly menu!"},
                               {"title": "  WEEKLY  menu"}])["notes"])

    def test_url(self):
        for url in ["example.com", "https://", "file:///docs", "https://[",
                    "http://me:secret@example.com", "https://host:xyz", "https://a b"]:
            self.assertTrue(check({"url": url})["errors"])

    def test_bad_input(self):
        for bad in [None, [], {}, [None], "draft"]:
            with self.assertRaises(ValueError):
                check(bad)
        for bad in [{"title": 0}, {"description": " "}, {"titel": "typo"}]:
            self.assertTrue(check(bad)["errors"])

    def test_bundled_example(self):
        sample = Path("SKILL.md").read_text(encoding="utf8").split("<<'JSON'\n")[1].split("\nJSON")[0]
        result = subprocess.run([sys.executable, "scripts/check.py"], input=sample,
                                text=True, capture_output=True, check=True)
        self.assertFalse(json.loads(result.stdout)["errors"])
