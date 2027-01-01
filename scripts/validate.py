#!/usr/bin/env python3
"""Validate the static collection and example schema invariants (not legal compliance)."""
import json, re
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
def validate(root=ROOT):
    catalog = json.loads((root / "catalog.json").read_text(encoding="utf-8"))
    names = set()
    for skill in catalog["skills"]:
        name = skill["name"]
        assert name not in names and re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name) and len(name) <= 64, name
        names.add(name)
        file = root / skill["path"]
        assert file == root / "skills" / name / "SKILL.md" and file.is_file(), name
        front = file.read_text(encoding="utf-8").split("---", 2)[1].strip().splitlines()
        assert front[0] == "name: " + name, name
        description = json.loads(front[1].split("description: ", 1)[1])
        assert isinstance(description, str) and 0 < len(description) <= 1024, name
        assert (file.parent / "references/legal.md").is_file(), name
        for doc in ("README.md", "README.pt-BR.md", "llms.txt"):
            assert skill["path"] in (root / doc).read_text(encoding="utf-8"), (name, doc)
    assert names == {f.parent.name for f in (root / "skills").glob("*/SKILL.md")}
    cases = json.loads((root / "tests/cases.json").read_text(encoding="utf-8"))
    assert {x["skill"] for x in cases} == names
    schema = json.loads((root / "schemas/report.schema.json").read_text())
    report = json.loads((root / "examples/report.json").read_text())
    assert set(report) == set(schema["required"])
    assert report["recommendation"] in schema["properties"]["recommendation"]["enum"]
    f_schema = schema["properties"]["findings"]["items"]
    for f in report["findings"]:
        assert set(f) == set(f_schema["required"])
        for key in ("skill","severity","confidence","status"):
            assert f[key] in f_schema["properties"][key]["enum"]
        for e in f["evidence"]:
            assert set(e) == {"location","kind","observation"}
    return len(names)
if __name__ == "__main__":
    print(f"Validated {validate()} skills and example report invariants.")
