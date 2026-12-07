"""Tests du catalogue de profils et de l'initialisation sans écrasement."""
import importlib.util
import json
import shutil
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "profiles.py"
SPEC = importlib.util.spec_from_file_location("project_profiles", SCRIPT)
module = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(module)
REPO = SCRIPT.parents[1]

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

    def test_init_creates_expected_files_in_target_root(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            shutil.copytree(REPO / "profiles", root / "profiles")
            data = module.save_project("Demo", "Test", ["android"], root=root)
            self.assertEqual(data["profiles"], ["android"])
            self.assertTrue((root / ".blobora-project.json").is_file())
            self.assertTrue((root / "docs" / "PROJECT-PROFILE.md").is_file())
            self.assertIn("Android", (root / "docs" / "PROJECT-PROFILE.md").read_text())

    def test_existing_config_is_not_overwritten(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            shutil.copytree(REPO / "profiles", root / "profiles")
            config = root / ".blobora-project.json"
            config.write_text('{"keep": true}', encoding="utf-8")
            with self.assertRaises(FileExistsError):
                module.save_project("No overwrite", "", [], root=root)
            self.assertEqual(config.read_text(encoding="utf-8"), '{"keep": true}')

    def test_force_replaces_generated_files_only(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            shutil.copytree(REPO / "profiles", root / "profiles")
            (root / "README.md").write_text("keep", encoding="utf-8")
            module.save_project("Demo", "", ["web"], root=root)
            module.save_project("Demo 2", "", ["android"], force=True, root=root)
            self.assertEqual((root / "README.md").read_text(), "keep")
            self.assertEqual(json.loads((root / ".blobora-project.json").read_text())["profiles"], ["android"])

if __name__ == "__main__":
    unittest.main()
