import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
import zipfile

SAMPLE = Path("examples/font-check.pptx")


class CheckerTests(unittest.TestCase):
    def check_deck(self, path, minimum, expected_code):
        result = subprocess.run(
            [sys.executable, "32_PPTX_FONT_GATE_NATIVE_PT.py", str(path), "--minimum", str(minimum)],
            capture_output=True, env=dict(os.environ, PYTHONIOENCODING="cp1252")
        )
        self.assertEqual(result.returncode, expected_code, result.stderr)
        return json.loads(result.stdout)

    def test_sample(self):
        report = self.check_deck(SAMPLE, 18, 0)
        self.assertEqual(report["native_text_shapes"], 6)
        self.assertFalse(any(slide["layout_review"] for slide in report["slides"]))

    def test_small_text(self):
        report = self.check_deck(SAMPLE, 22, 1)
        self.assertEqual(report["failed_slide_numbers"], [1, 2, 3])

    def test_layout_warnings(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "layout.pptx"
            with zipfile.ZipFile(SAMPLE) as source, zipfile.ZipFile(path, "w") as output:
                for name in source.namelist():
                    data = source.read(name)
                    if name == "ppt/slides/slide1.xml":
                        data = data.replace(b'rtl="1"', b'rtl="0"', 1)
                        data = data.replace(b'algn="r"', b'algn="l"', 1)
                        data = data.replace(b'cy="822960"', b'cy="12700"', 1)
                    output.writestr(name, data)
            warnings = self.check_deck(path, 18, 0)["slides"][0]["layout_review"]
            self.assertEqual(warnings[0]["rtl"], "0")
            self.assertEqual(warnings[0]["alignment"], "l")
            self.assertEqual(warnings[1]["check"], "Possible vertical overflow")
