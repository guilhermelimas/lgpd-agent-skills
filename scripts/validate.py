#!/usr/bin/env python3
"""Validate the static collection, plugin manifests, example report and eval cases (not legal compliance)."""
import json, re
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
AUDIT_ASSETS = "skills/lgpd-audit/assets"
# Words that would give the answer away to the agent under test.
LEAKS = re.compile(r"\b(insecure|vulnerab\w*|deliberately|on purpose|violates?|noncompliant|expected (?:finding|result)|defect|control case)\b", re.I)

def read(path):
    return path.read_text(encoding="utf-8")

def load(path):
    return json.loads(read(path))

def validate_skills(root):
    catalog = load(root / "catalog.json")
    names = set()
    for skill in catalog["skills"]:
        name = skill["name"]
        assert name not in names and re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name) and len(name) <= 64, name
        names.add(name)
        file = root / skill["path"]
        assert file == root / "skills" / name / "SKILL.md" and file.is_file(), name
        front = read(file).split("---", 2)[1].strip().splitlines()
        assert front[0] == "name: " + name, name
        description = json.loads(front[1].split("description: ", 1)[1])
        # Long descriptions are the first to be cut when many skills are installed.
        assert isinstance(description, str) and 0 < len(description) <= 400, (name, "description over 400 characters")
        assert description == skill["description"], (name, "catalog.json has another description")
        assert (file.parent / "references/legal.md").is_file(), name
        # Every file a skill cites must travel with its folder when copied alone.
        for cited in re.findall(r"`((?:references|assets|scripts)/[^`]+)`", read(file)):
            assert (file.parent / cited).is_file(), (name, cited)
        for doc in ("README.md", "README.pt-BR.md", "llms.txt"):
            assert skill["path"] in read(root / doc), (name, doc)
    assert names == {f.parent.name for f in (root / "skills").glob("*/SKILL.md")}
    return names

def validate_manifests(root):
    plugin = load(root / ".claude-plugin/plugin.json")
    market = load(root / ".claude-plugin/marketplace.json")
    assert [(p["name"], p["source"]) for p in market["plugins"]] == [(plugin["name"], "./")]
    citation = re.search(r"^version: (\S+)$", read(root / "CITATION.cff"), re.M).group(1)
    versions = {plugin["version"], load(root / "catalog.json")["version"], citation}
    assert len(versions) == 1, versions

def validate_report(root):
    schema = load(root / AUDIT_ASSETS / "report.schema.json")
    report = load(root / AUDIT_ASSETS / "report.example.json")
    assert set(report) == set(schema["required"])
    assert report["recommendation"] in schema["properties"]["recommendation"]["enum"]
    f_schema = schema["properties"]["findings"]["items"]
    for f in report["findings"]:
        assert set(f) == set(f_schema["required"])
        for key in ("skill", "severity", "confidence", "status"):
            assert f[key] in f_schema["properties"][key]["enum"]
        for e in f["evidence"]:
            assert set(e) == {"location", "kind", "observation"}
            path, line = e["location"].rsplit(":", 1)
            assert 0 < int(line) <= len(read(root / path).splitlines()), e["location"]

def validate_evals(root, names):
    """Each skill needs a case with a defect, a control and a cross-file case, and no case may reveal its answer."""
    seen = {name: set() for name in names}
    setups = set()
    for case in sorted(p for p in (root / "evals").iterdir() if p.is_dir() and p.name != "results"):
        meta = read(case / "case.yaml")
        assert f"\nname: {case.name}\n" in meta, case.name
        tags = re.search(r"^tags: \[([a-z-]+), (defect|control)(, (?:cross-file|large))?\]$", meta, re.M)
        assert tags, (case.name, "tags must be [skill, defect|control] plus an optional cross-file or large")
        skill, kind, scale = tags.groups()
        seen[skill].add("cross-file" if scale == ", cross-file" else kind)
        setups.add(read(case / "setup.sh"))
        prompt = read(case / "prompt.md").split("---", 2)[2].strip()
        fixtures = [f for f in (case / "files").rglob("*") if f.is_file()]
        assert prompt and fixtures, case.name
        for text in (prompt, *map(read, fixtures)):
            assert not LEAKS.search(text), (case.name, LEAKS.search(text).group())
        assert not any(name in prompt for name in names), (case.name, "prompt names a skill")
        for name in names:
            assert prompt not in read(root / "skills" / name / "SKILL.md"), (case.name, name)
        rubrics = [read(g) for g in (case / "graders").glob("*.md") if "type: llm" in read(g)]
        assert rubrics and all("\nPASS if " in r and "\nFAIL if " in r for r in rubrics), case.name
        assert skill in read(case / "graders/skill-fired.md"), case.name
    assert len(setups) == 1, "setup.sh must be the same in every case"
    assert all(kinds == {"defect", "control", "cross-file"} for kinds in seen.values()), seen

def validate_triggers(root, names):
    """Both splits need prompts for every skill and prompts where no skill should fire."""
    triggers = load(root / "evals/triggers.json")
    assert len({t["id"] for t in triggers}) == len(triggers), "repeated id"
    descriptions = " ".join(s["description"] for s in load(root / "catalog.json")["skills"])
    for t in triggers:
        assert t["split"] in {"tune", "heldout"} and t["prompt"] and t["files"], t["id"]
        assert not any(name in t["prompt"] for name in names), (t["id"], "prompt names a skill")
        assert t["prompt"] not in descriptions, t["id"]
    for split in ("tune", "heldout"):
        assert {t["skill"] for t in triggers if t["split"] == split} == names | {None}, split

def validate(root=ROOT):
    names = validate_skills(root)
    validate_manifests(root)
    validate_report(root)
    validate_evals(root, names)
    validate_triggers(root, names)
    return len(names)

if __name__ == "__main__":
    print(f"Validated {validate()} skills, plugin manifests, example report and eval cases.")
