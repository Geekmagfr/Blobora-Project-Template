"""Tests unitaires du Project Hub."""
import importlib.util
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "hub.py"
SPEC = importlib.util.spec_from_file_location("hub_tools", SCRIPT)
hub = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(hub)

class HubTests(unittest.TestCase):
    def tree(self, root):
        (root / "hub/public").mkdir(parents=True)
        (root / "hub/internal").mkdir(parents=True)
        (root / "hub/public/index.md").write_text("[Page](features.md)", encoding="utf-8")
        (root / "hub/public/features.md").write_text("# Page", encoding="utf-8")
        (root / "hub/internal/index.md").write_text("# Interne", encoding="utf-8")

    def test_valid_tree(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp); self.tree(root)
            self.assertEqual([], hub.validate_hub(root))

    def test_missing_link_and_image(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp); self.tree(root)
            (root / "hub/public/index.md").write_text("![Missing](img/no.png)", encoding="utf-8")
            self.assertTrue(any("cible introuvable" in e for e in hub.validate_hub(root)))

    def test_public_cannot_link_to_internal(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp); self.tree(root)
            (root / "hub/public/index.md").write_text("[Privé](../internal/index.md)", encoding="utf-8")
            self.assertTrue(any("sortant de l'espace public" in e for e in hub.validate_hub(root)))

if __name__ == "__main__":
    unittest.main()
