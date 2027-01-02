#!/usr/bin/env python3
"""Measure which skill Claude Code picks for each prompt (calls the model and uses your account).

Prompts: evals/triggers.json, plus the prompts of the cases in evals/ for the "tune" split.
Nothing is judged by a model: the script only reads which skill was called.
"""
import argparse, json, re, shutil, subprocess, sys, tempfile
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
CASE = '---\nmax_turns: 25\nallowed_tools: [Read, Glob, Grep, Skill]\n---\n\n'
YAML = 'schema_version: "1.1"\nname: {id}\ncontext:\n  scaffold_script: setup.sh\n'
SETUP = '#!/usr/bin/env bash\nset -euo pipefail\ncp -R "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/files/." .\n'
GRADER = '---\ntype: tool_used\ntool: Skill\ninput_match: \'"skill"\\s*:\\s*"lgpd:{skill}"\'\n---\n'

def prompts(split):
    items = [t for t in json.loads((ROOT / "evals/triggers.json").read_text(encoding="utf-8")) if t["split"] == split]
    if split == "tune":
        for case in sorted((ROOT / "evals").glob("*/case.yaml")):
            tags = re.search(r"^tags: \[(.+)\]$", case.read_text(encoding="utf-8"), re.M).group(1).split(", ")
            if len(tags) == 2:  # the cross-file and large cases are not used for tuning
                files = {str(f.relative_to(case.parent / "files")): f.read_text(encoding="utf-8")
                         for f in (case.parent / "files").rglob("*") if f.is_file()}
                prompt = (case.parent / "prompt.md").read_text(encoding="utf-8").split("---", 2)[2].strip()
                items.append({"id": case.parent.name, "skill": tags[0], "prompt": prompt, "files": files})
    return items

def build(plugin, skills_root, items):
    shutil.copytree(skills_root / "skills", plugin / "skills")
    shutil.copytree(ROOT / ".claude-plugin", plugin / ".claude-plugin")
    names = sorted(p.name for p in (plugin / "skills").iterdir() if p.is_dir())
    for item in items:
        case = plugin / "evals" / item["id"]
        (case / "graders").mkdir(parents=True)
        (case / "prompt.md").write_text(CASE + item["prompt"] + "\n", encoding="utf-8")
        (case / "case.yaml").write_text(YAML.format(id=item["id"]), encoding="utf-8")
        (case / "setup.sh").write_text(SETUP, encoding="utf-8")
        for name, text in item["files"].items():
            target = case / "files" / name
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(text, encoding="utf-8")
        for name in names:
            (case / "graders" / f"{name}.md").write_text(GRADER.format(skill=name), encoding="utf-8")

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--split", choices=["tune", "heldout"], default="tune")
    ap.add_argument("--model", default="haiku")
    ap.add_argument("--runs", type=int, default=3)
    ap.add_argument("--skills-from", type=Path, default=ROOT, help="checkout whose skills/ are tested, to compare versions")
    ap.add_argument("--max-cost-usd", type=float, default=2)
    ap.add_argument("--shards", type=int, default=5, help="runner processes at the same time; lower it on a small machine")
    ap.add_argument("-j", type=int, default=6, help="agent runs at the same time in each process")
    ap.add_argument("--json", type=Path, help="also save the raw result here")
    args = ap.parse_args()
    items = prompts(args.split)
    with tempfile.TemporaryDirectory() as tmp:
        jobs = []
        for n in range(args.shards):  # independent parts, run at the same time
            part = Path(tmp) / str(n)
            build(part / "plugin", args.skills_from, items[n::args.shards])
            jobs.append((part / "out.json", subprocess.Popen(
                ["claude", "plugin", "eval", str(part / "plugin"), "--scaffold", "--trust-plugin", "--no-publish",
                 "--ablation", "none", "--model", args.model, "--runs", str(args.runs), "-j", str(args.j),
                 "--max-cost-usd", str(args.max_cost_usd / args.shards), "--output-dir", str(part / "report"),
                 "--json", str(part / "out.json")], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)))
        for _, job in jobs:
            job.wait()
        if not all(out.is_file() for out, _ in jobs):
            sys.exit("claude plugin eval produced no result; run it by hand on this repository to see why")
        parts = [json.loads(out.read_text(encoding="utf-8")) for out, _ in jobs]
    result = {"cases": sorted((c for p in parts for c in p["cases"]), key=lambda c: c["name"]),
              "costUsd": sum(p["costUsd"] for p in parts), "partial": any(p["partial"] for p in parts)}
    if args.json:
        args.json.write_text(json.dumps(result, ensure_ascii=False), encoding="utf-8")
    expected = {i["id"]: i["skill"] for i in items}
    runs = any_lgpd = right = quiet = negatives = errors = 0
    for case in result["cases"]:
        want, row = expected[case["name"]], []
        for run in (r for arm in case["arms"].values() for r in arm):
            errors += bool(run["error"])
            fired = [g["name"] for g in run["graders"] if g["passed"]]
            row.append("+".join(fired) or "-")
            if want:
                runs += 1; any_lgpd += bool(fired); right += want in fired or "lgpd-audit" in fired
            else:
                negatives += 1; quiet += not fired
        print(f"{case['name']:32} {' | '.join(row)}")
    print(f"\n{args.split}, {args.model}: a skill fired in {any_lgpd}/{runs} runs, the expected one or lgpd-audit in {right}/{runs}; "
          f"stayed quiet in {quiet}/{negatives} unrelated runs; {errors} runs with error; US$ {result['costUsd']:.2f}"
          + ("; PARTIAL RESULT" if result["partial"] else ""))

if __name__ == "__main__":
    main()
