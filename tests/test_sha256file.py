import subprocess
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory


SCRIPT = Path(__file__).resolve().parents[1] / "sha256file.py"


class CommandTests(unittest.TestCase):
    def run_command(self, *args, **kwargs):
        return subprocess.run(
            [sys.executable, str(SCRIPT), *args], capture_output=True, text=True, **kwargs
        )

    def test_prints_verifies_and_rejects_mismatch(self):
        expected = "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad"
        with TemporaryDirectory() as directory:
            path = Path(directory) / "sample.bin"
            path.write_bytes(b"abc")
            for args in ((), ("--expect", expected.upper())):
                result = self.run_command(str(path), *args)
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual(result.stdout, expected + "\n")
            result = self.run_command(str(path), "--expect", "0" * 64)
            self.assertEqual(result.returncode, 1)
            self.assertIn("checksum mismatch", result.stderr)

    def test_reports_unreadable_input_and_invalid_digest(self):
        with TemporaryDirectory() as directory:
            path = str(Path(directory) / "missing")
            self.assertEqual(self.run_command(path).returncode, 1)
            self.assertEqual(self.run_command(path, "--expect", "bad").returncode, 2)

