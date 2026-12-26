import subprocess
import sys
import unittest
from pathlib import Path


class ExampleFolderTest(unittest.TestCase):
    def test_suggested_names(self):
        root = Path(__file__).resolve().parent
        result = subprocess.run(
            [sys.executable, "wp_image_prep.py", "examples"],
            cwd=root,
            check=True,
            capture_output=True,
            text=True,
        )
        suggestions = [
            line.rsplit(" (", 1)[0] for line in result.stdout.splitlines()
        ]
        self.assertEqual(suggestions, [
            "Blue Sky.PNG -> blue-sky.png",
            "Green__Hills 02.png -> green-hills-02.png",
            "Sunset (Wide)!.png -> sunset-wide.png",
        ])
