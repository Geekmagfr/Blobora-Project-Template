"""Tests structurels du catalogue déclaratif de validations CI-03."""
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCHEMA_PATH = ROOT / "schemas" / "validation-catalog.schema.json"
EXAMPLE_PATH = ROOT / "examples" / "validation-catalog.example.json"

CATEGORIES = {
    "code", "tests", "compatibility", "security",
    "contracts", "documentation", "delivery", "infrastructure",
}
LEVELS = {"pr_fast", "pr_full", "compatibility", "release", "maintenance"}
PLATFORMS = {"macos", "linux", "windows", "android", "ios", "web", "all"}
TOP_LEVEL_KEYS = {"schema_version", "project", "description", "checks"}
CHECK_KEYS = {
    "id", "name", "description", "category", "level",
    "gate", "required", "platforms", "execution",
}
EXECUTION_KEYS = {"mode", "workflow_file", "job_name"}


class ValidationCatalogTests(unittest.TestCase):
    def load_json(self, path):
        return json.loads(path.read_text(encoding="utf-8"))

    def test_schema_and_example_are_valid_json(self):
        schema = self.load_json(SCHEMA_PATH)
        catalog = self.load_json(EXAMPLE_PATH)
        self.assertEqual(schema["$schema"], "https://json-schema.org/draft/2020-12/schema")
        self.assertEqual(schema["properties"]["schema_version"]["const"], 1)
        self.assertEqual(catalog["schema_version"], 1)

    def test_example_obeys_catalog_contract(self):
        catalog = self.load_json(EXAMPLE_PATH)
        self.assertLessEqual(set(catalog), TOP_LEVEL_KEYS)
        self.assertTrue({"schema_version", "project", "checks"} <= set(catalog))
        self.assertIsInstance(catalog["project"], str)
        self.assertTrue(catalog["project"].strip())
        self.assertIsInstance(catalog["checks"], list)

        identifiers = []
        for check in catalog["checks"]:
            self.assertLessEqual(set(check), CHECK_KEYS)
            self.assertEqual(set(check), CHECK_KEYS)
            self.assertRegex(check["id"], r"^[a-z0-9][a-z0-9._-]*$")
            identifiers.append(check["id"])
            self.assertTrue(check["name"].strip())
            self.assertTrue(check["description"].strip())
            self.assertIn(check["category"], CATEGORIES)
            self.assertIn(check["level"], LEVELS)
            self.assertIn(check["gate"], {"blocking", "advisory", "manual"})
            self.assertIsInstance(check["required"], bool)
            self.assertTrue(check["platforms"])
            self.assertTrue(set(check["platforms"]) <= PLATFORMS)

            execution = check["execution"]
            self.assertLessEqual(set(execution), EXECUTION_KEYS)
            if execution["mode"] == "github_actions":
                self.assertEqual(set(execution), EXECUTION_KEYS)
                self.assertRegex(
                    execution["workflow_file"],
                    r"^\.github/workflows/[A-Za-z0-9._/-]+\.ya?ml$",
                )
                self.assertTrue(execution["job_name"].strip())
                self.assertIn(check["gate"], {"blocking", "advisory"})
            elif execution["mode"] == "manual":
                self.assertEqual(set(execution), {"mode"})
                self.assertEqual(check["gate"], "manual")
            else:
                self.fail(f"Unsupported execution mode: {execution['mode']}")

        self.assertEqual(len(identifiers), len(set(identifiers)))

    def test_catalog_contains_no_executable_payload(self):
        catalog = self.load_json(EXAMPLE_PATH)
        forbidden = {"command", "command_line", "script", "args", "shell", "installer", "url"}

        def inspect(value):
            if isinstance(value, dict):
                self.assertFalse(forbidden.intersection(value))
                for child in value.values():
                    inspect(child)
            elif isinstance(value, list):
                for child in value:
                    inspect(child)

        inspect(catalog)

    def test_agent_contract_documents_catalog_safety(self):
        contract = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
        self.assertIn(".blobora-validation.json", contract)
        self.assertIn("strictement déclaratif", contract)
        self.assertIn("`.blobora-validation.json`", contract)


if __name__ == "__main__":
    unittest.main()
