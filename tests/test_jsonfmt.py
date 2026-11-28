import subprocess
import sys
import unittest
from pathlib import Path


SCRIPT = Path(__file__).resolve().parents[1] / "jsonfmt.py"


class CommandTests(unittest.TestCase):
    def run_command(self, *args, **kwargs):
        return subprocess.run(
            [sys.executable, str(SCRIPT), *args], capture_output=True, text=True, **kwargs
        )

    def test_formats_and_sorts_stdin(self):
        result = self.run_command("--sort-keys", input='{"z":1,"a":"test"}')
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout, '{\n  "a": "test",\n  "z": 1\n}\n')

    def test_rejects_invalid_input_without_partial_output(self):
        for source in ("[", "NaN", "1e999"):
            with self.subTest(source=source):
                result = self.run_command(input=source)
                self.assertEqual(result.returncode, 1)
                self.assertEqual(result.stdout, "")
                self.assertIn("jsonfmt:", result.stderr)

