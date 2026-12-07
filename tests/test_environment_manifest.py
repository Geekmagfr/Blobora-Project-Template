"""Tests de cohérence du manifeste d'environnement et de son exemple."""
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCHEMA_PATH = ROOT / "schemas" / "environment-manifest.schema.json"
MANIFEST_PATH = ROOT / ".blobora-environment.json"
EXAMPLE_PATH = ROOT / "docs" / "ENVIRONMENT-MANIFEST-EXAMPLE.json"

class EnvironmentManifestTests(unittest.TestCase):
    def load_json(self, path):
        return json.loads(path.read_text(encoding="utf-8"))

    def test_schema_and_manifests_are_valid_json(self):
        schema = self.load_json(SCHEMA_PATH)
        manifest = self.load_json(MANIFEST_PATH)
        example = self.load_json(EXAMPLE_PATH)
        self.assertEqual(schema["$schema"], "https://json-schema.org/draft/2020-12/schema")
        self.assertEqual(schema["properties"]["schema_version"]["const"], 1)
        self.assertEqual(manifest["schema_version"], 1)
        self.assertEqual(example["schema_version"], 1)

    def test_manifest_requirement_ids_are_unique_and_stable(self):
        manifest = self.load_json(MANIFEST_PATH)
        ids = [item["id"] for item in manifest["requirements"]]
        self.assertEqual(len(ids), len(set(ids)))
        for item_id in ids:
            self.assertRegex(item_id, r"^[a-z0-9][a-z0-9._-]*$")

    def test_detection_never_contains_arbitrary_commands(self):
        for path in (MANIFEST_PATH, EXAMPLE_PATH):
            data = self.load_json(path)
            for item in data["requirements"]:
                detection = item.get("detection", {})
                self.assertNotIn("args", detection)
                self.assertNotIn("command_line", detection)
                if detection.get("type") == "executable":
                    self.assertRegex(detection["command"], r"^[A-Za-z0-9._+-]+$")
                if detection.get("type") == "project_file":
                    relative = Path(detection["path"])
                    self.assertFalse(relative.is_absolute())
                    self.assertNotIn("..", relative.parts)
                    self.assertNotRegex(detection["path"], r"^[A-Za-z]:")

    def test_agent_contract_requires_manifest_maintenance(self):
        contract = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
        self.assertIn(".blobora-environment.json", contract)
        self.assertIn("même PR", contract)

if __name__ == "__main__":
    unittest.main()
