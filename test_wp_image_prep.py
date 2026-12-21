import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


class SizeLimitTests(unittest.TestCase):
    def run_cli(self, files, *args):
        with tempfile.TemporaryDirectory() as folder:
            for name, size in files.items():
                with Path(folder, name).open("wb") as file:
                    file.truncate(size)
            script = Path(__file__).with_name("wp_image_prep.py")
            return subprocess.run([sys.executable, str(script), folder, *args],
                                  text=True, capture_output=True)

    def test_custom_limit_flags_only_files_above_it(self):
        result = self.run_cli({"a.jpg": 1024, "b.png": 2048, "c.webp": 2049}, "--max-kb", "2")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout.splitlines(), [
            "a.jpg -> a.jpg (1 KB)",
            "b.png -> b.png (2 KB)",
            "c.webp -> c.webp (2 KB) OVERSIZED",
        ])

    def test_default_is_500_kb(self):
        result = self.run_cli({"My Pic.JPG": 500 * 1024, "other.jpeg": 501 * 1024})
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout.splitlines(), [
            "My Pic.JPG -> my-pic.jpg (500 KB)",
            "other.jpeg -> other.jpeg (501 KB) OVERSIZED",
        ])

    def test_rejects_negative_limit(self):
        result = self.run_cli({}, "--max-kb", "-1")
        self.assertEqual(result.returncode, 2)
        self.assertIn("--max-kb", result.stderr)
