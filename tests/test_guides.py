import re
import unittest
from pathlib import Path

from tools.build_method import ROOT, assemble


class GuideTests(unittest.TestCase):
    def test_attachment_matches_guides(self):
        attachment = (ROOT / "Presentation-Method.txt").read_text(encoding="utf-8")
        self.assertEqual(attachment, assemble(), "Run python tools/build_method.py")

    def test_reader_links(self):
        for name in ("README.md", "README.en.md", "FAQ.md", "examples/README.md", "TECHNICAL.md"):
            document = ROOT / name
            for href in re.findall(r"\]\(([^)]+)\)", document.read_text(encoding="utf-8")):
                path = href.split("#")[0].split("?")[0]
                if path and not path.startswith("https://"):
                    self.assertTrue((document.parent / Path(path)).is_file(), (name, href))
