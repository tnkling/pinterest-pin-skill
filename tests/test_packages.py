from pathlib import Path
import re
from tempfile import TemporaryDirectory
import unittest
from zipfile import ZipFile

from tools.package import build, NAME


class Packages(unittest.TestCase):
    def test_portable_uploads(self):
        with TemporaryDirectory() as temp:
            build(Path(temp))
            with ZipFile(Path(temp) / (NAME + ".zip")) as claude, \
                    ZipFile(Path(temp) / (NAME + "-gemini.zip")) as gemini:
                self.assertIsNone(claude.testzip())
                self.assertIsNone(gemini.testzip())
                self.assertEqual({NAME + "/" + n for n in gemini.namelist()},
                                 set(claude.namelist()))
                for name in gemini.namelist():
                    self.assertEqual(gemini.read(name), claude.read(NAME + "/" + name))
                    self.assertIn(Path(name).suffix, {".md", ".txt", ".py"})
                skill = gemini.read("SKILL.md").decode()
                for ref in re.findall(r"\]\((references/[^)]+)\)", skill):
                    self.assertIn(ref, gemini.namelist())
                self.assertIn("scripts/check.py", gemini.namelist())
