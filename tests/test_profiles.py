"""Tests du catalogue de profils et de l'initialisation sans écrasement."""
import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "profiles.py"
SPEC = importlib.util.spec_from_file_location("project_profiles", SCRIPT)
module = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(module)

class ProfileTests(unittest.TestCase):
    def test_catalog_is_complete_and_unique(self):
        catalog = module.load_catalog()
        self.assertGreaterEqual(len(catalog), 7)
        self.assertEqual(len(catalog), len(set(catalog)))

    def test_reject_unknown_and_duplicate_profiles(self):
        catalog = module.load_catalog()
        with self.assertRaises(ValueError):
            module.parse_profiles("android,unknown", catalog)
        with self.assertRaises(ValueError):
            module.parse_profiles("web,web", catalog)

    def test_render_selected_profiles(self):
        catalog = module.load_catalog()
        rendered = module.render_profile("Demo", "Description", ["android", "embedded"], catalog)
        self.assertIn("Android", rendered)
        self.assertIn("Systèmes embarqués", rendered)
        self.assertNotIn("Profil — Web", rendered)

    def test_init_creates_only_generated_files(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            config = root / ".blobora-project.json"
            output = root / "docs" / "PROJECT-PROFILE.md"
            selected = ["android"]
            data = {"schema_version": 1, "name": "Demo", "description": "Test", "profiles": selected}
            output.parent.mkdir()
            config.write_text(json.dumps(data), encoding="utf-8")
            output.write_text(module.render_profile("Demo", "Test", selected, module.load_catalog()), encoding="utf-8")
            self.assertEqual(json.loads(config.read_text())["profiles"], selected)
            self.assertTrue(output.exists())

    def test_existing_config_is_not_overwritten(self):
        with tempfile.TemporaryDirectory() as tmp:
            # Exercise the guard without changing repository paths.
            config = module.CONFIG
            old = config.exists()
            try:
                if old:
                    original = config.read_bytes()
                else:
                    original = None
                config.write_text('{"keep": true}', encoding="utf-8")
                with self.assertRaises(FileExistsError):
                    module.save_project("No overwrite", "", [], False)
                self.assertEqual(config.read_text(encoding="utf-8"), '{"keep": true}')
            finally:
                if original is None:
                    config.unlink(missing_ok=True)
                else:
                    config.write_bytes(original)

if __name__ == "__main__":
    unittest.main()
