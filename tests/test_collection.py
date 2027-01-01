import sys, json, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from validate import validate
class TestCollection(unittest.TestCase):
    def test_catalog(self):
        self.assertEqual(validate(ROOT), 11)
    def test_unknown_status_is_not_failure(self):
        schema=json.loads((ROOT/"schemas/report.schema.json").read_text())
        states=schema["properties"]["findings"]["items"]["properties"]["status"]["enum"]
        self.assertEqual(set(states),{"UNKNOWN","FAIL","PASS","NOT_APPLICABLE"})
    def test_all_skills_have_synthetic_cases(self):
        cases=json.loads((ROOT/"tests/cases.json").read_text())
        self.assertEqual(len({x["id"] for x in cases}),11)
        self.assertTrue(all(x["scenario"] and x["expected"] for x in cases))
if __name__=="__main__": unittest.main()
