import json, shutil, sys, tempfile, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from validate import AUDIT_ASSETS, validate

class TestCollection(unittest.TestCase):
    def test_catalog(self):
        self.assertEqual(validate(ROOT), 11)

    def test_unknown_status_is_not_failure(self):
        schema = json.loads((ROOT / AUDIT_ASSETS / "report.schema.json").read_text(encoding="utf-8"))
        states = schema["properties"]["findings"]["items"]["properties"]["status"]["enum"]
        self.assertEqual(set(states), {"UNKNOWN", "FAIL", "PASS", "NOT_APPLICABLE"})

class TestValidatorRejects(unittest.TestCase):
    """The validator must fail when a rule is broken, otherwise a green run means nothing."""
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name) / "repo"
        shutil.copytree(ROOT, self.root, ignore=shutil.ignore_patterns(".git", "results", "__pycache__", "*.png"))
        self.assertEqual(validate(self.root), 11)

    def edit(self, path, old, new):
        file = self.root / path
        text = file.read_text(encoding="utf-8")
        self.assertIn(old, text)
        file.write_text(text.replace(old, new, 1), encoding="utf-8")

    def assert_rejected(self):
        with self.assertRaises((AssertionError, FileNotFoundError)):
            validate(self.root)

    def test_answer_leaked_in_fixture(self):
        self.edit("evals/gym-members/files/members.js", "export const", "// insecure example\nexport const")
        self.assert_rejected()

    def test_prompt_naming_the_skill(self):
        self.edit("evals/gym-members/prompt.md", "Estamos", "Use sensitive-data. Estamos")
        self.assert_rejected()

    def test_skill_without_control_case(self):
        shutil.rmtree(self.root / "evals/customer-fields")
        self.assert_rejected()

    def test_cited_file_missing_from_skill_folder(self):
        (self.root / AUDIT_ASSETS / "report.schema.json").rename(self.root / "report.schema.json")
        self.assert_rejected()

    def test_version_mismatch(self):
        self.edit("CITATION.cff", "version: 0.2.0", "version: 9.9.9")
        self.assert_rejected()

if __name__ == "__main__":
    unittest.main()
