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
        for source in ("[", "NaN", "Infinity", "01"):
            with self.subTest(source=source):
                result = self.run_command(input=source)
                self.assertEqual(result.returncode, 1)
                self.assertEqual(result.stdout, "")
                self.assertIn("jsonfmt:", result.stderr)


    def test_preserves_number_tokens_in_nested_output(self):
        result = self.run_command("--sort-keys", input='{"z":[1e999,-0,1.2300],"a":0.1234567890123456789}')
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(
            result.stdout,
            '{\n  "a": 0.1234567890123456789,\n  "z": [\n    1e999,\n    -0,\n    1.2300\n  ]\n}\n',
        )

    def test_preserves_large_top_level_integer(self):
        number = "9" * 5000
        result = self.run_command(input=number)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout, number + "\n")
