"""Tests unitaires de la CLI locale Blobora (bibliothèque standard)."""
import importlib.util
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "blobora.py"
SPEC = importlib.util.spec_from_file_location("blobora_cli", SCRIPT)
cli = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(cli)

class BloboraCliTests(unittest.TestCase):
    def test_redacts_common_secret_assignments(self):
        value = cli.redact("api_key=abc123 password:topsecret")
        self.assertNotIn("abc123", value)
        self.assertNotIn("topsecret", value)
        self.assertIn("[REDACTED]", value)

    def test_redacts_github_token(self):
        token = "ghp_" + "A" * 36
        self.assertNotIn(token, cli.redact("token=" + token))

    def test_rejects_paths_outside_repository(self):
        with self.assertRaises(cli.BloboraError):
            cli.safe_path("../outside")

    def test_ignores_sensitive_file_names(self):
        self.assertTrue(cli.is_sensitive(Path(".env")))
        self.assertTrue(cli.is_sensitive(Path("credentials.json")))
        self.assertTrue(cli.is_sensitive(Path(".npmrc")))
        self.assertFalse(cli.is_sensitive(Path("README.md")))

    def test_report_path_cannot_escape_local_directory(self):
        with self.assertRaises(cli.BloboraError):
            cli.write_local("../outside.txt", "nope")

if __name__ == "__main__":
    unittest.main()
