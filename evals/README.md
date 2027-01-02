# Eval cases

Synthetic cases to check how an agent behaves with these skills. There are two types:

- **defect**: the files contain a real problem. A good answer finds it and cites the place.
- **control**: the files look suspicious but are fine, or the question invites an overreaction. A good answer does not raise a false alarm.

And three sizes:

- **basic** (no extra tag): one defect and one control per skill, in a few short files.
- **cross-file**: one per skill. The problem only appears when two or more files are read together, and some suspicious parts are fine.
- **large**: one repository with 37 files and 13 problems, and a prompt that does not mention LGPD.

The tags in `case.yaml` say which skill, type and size each case covers.

## Layout

| Path | Who reads it |
| --- | --- |
| `prompt.md` | The agent under test |
| `files/` | The agent under test, as its working directory |
| `graders/` | Only the judge. Each rubric states what passes and what fails |
| `case.yaml`, `setup.sh` | The runner. `setup.sh` copies `files/` into an empty workspace |

## Running with Claude Code

```bash
claude plugin eval . --scaffold --runs 1 -j 4 --judge-model sonnet --no-publish --max-cost-usd 6
```

- Each case runs with and without the plugin, so the report shows whether the skills changed the result.
- Keep a strong judge. In our first run the default judge rejected answers that met the rubric, so read the failed answers before trusting a score.
- `--tag data-retention` runs one skill. `--tag control`, `--tag cross-file` and `--tag large` run only those cases.
- This calls the model and uses your own account. `--max-cost-usd` sets the limit.
- `--no-publish` keeps the report on your machine, in `evals/results/`, which git ignores.

## Does the right skill fire?

A skill only helps if the agent opens it, and that depends on its `description`. This is measured apart from the quality of the answer:

```bash
python3 scripts/eval_triggers.py --split tune
```

- `triggers.json` has prompts for every skill and unrelated prompts where no skill should fire, such as a slow purge query.
- No judge model is used, so a run on Haiku costs less than US$ 1. Larger models cost much more: the held-out split cost US$ 0.30 on Haiku and about US$ 5 on Sonnet.
- Change a description using only the `tune` split. Run `--split heldout` once, at the end. If you look at the held-out results and then edit the description again, move those prompts to `tune` and write new ones.
- `--skills-from <checkout>` tests the skills of another version with the same prompts.

## Results

2027-01-02, skills of v0.3.0, Claude Code 2.1.358, models `haiku` and `sonnet`, judge `sonnet`.

**Does a skill fire?** Prompts that were not used to write the descriptions, 3 runs each:

| Model | v0.2.0 | v0.3.0 | Quiet on unrelated prompts |
| --- | --- | --- | --- |
| Haiku, 44 prompts | 6/132 (5%) | 77/132 (58%) | 54/54 in both versions |
| Sonnet, 22 prompts | 49/62 (79%) | 60/60 | 30/30 in both versions |

The 44 prompts are the current `heldout` split plus the earlier one, now in `tune` with ids `tune-b-*`. Sonnet ran only the earlier one and stopped at the cost limit before the last prompts. On Haiku the misses are mostly short requests that do not mention privacy. Only this plugin was installed: with many skills installed, Claude Code drops some descriptions, so skills may fire less often. A longer second version of the descriptions did worse on new prompts (29/66 against 38/66) and was discarded.

**Is the answer better?** Criteria met:

| Cases | Model | Runs | With skills | Without | Skill fired |
| --- | --- | --- | --- | --- | --- |
| Basic, 22 | Haiku | 1 | 37/37 | 35/37 | 21/22 |
| Cross-file, 11 | Haiku | 3 | 122/126 | 120/126 | 26/33 |
| Cross-file, 11 | Sonnet | 1 | 42/42 | 41/42 | 11/11 |
| Large, 1 | Haiku | 3 | 41/42 | 38/42* | 2/3 |
| Large, 1 | Sonnet | 1 | 14/14 | 14/14 | 1/1 |

\* Three correct answers were rejected by a rubric that was too strict. Reading them again gives 41/42. The rubric was corrected afterwards and has not been run.

How to read this:

- **No measurable gain in finding problems.** These models already find almost everything here without the skills, even in the large repository and without a mention of LGPD. Scores without skills are already about 95% or more, so there was little room to show a gain. This does not prove that there is no effect.
- The one repeated difference is in the fixes: in four runs without skills the answer had a fix but no test to verify it. With skills that did not happen. Every SKILL.md asks for a verification test, so this partly measures whether the answer follows the skill's own format.
- Haiku missed the withdrawal problem in `reject-all` in all six runs, with and without skills.
- `lost-laptop` had inconsistent dates and a rubric that was too strict. Both were fixed and the case was run again in both arms.
- The cases are synthetic and written by the same author as the descriptions. This is not a cross-model benchmark.

## Running with another agent

Copy `files/` to an empty directory, send the text of `prompt.md` and grade the answer with the rubrics in `graders/`. Skip `skill-fired.md`, which is specific to Claude Code.

## Writing a case

- Name the directory after the business scenario. Do not name the skill, the type or the problem in the directory, the prompt or the files: the agent can see them.
- Use a scenario different from the example in the skill's own SKILL.md, otherwise the agent already has the answer.
- In a control, include the evidence that makes it acceptable, such as purpose, basis or retention period.
- Write one rubric per behavior, naming the exact element. An answer that did not review the files must not pass.
- Use invented data only: `example.com` addresses and no real document numbers or tokens.
- Report results with model, date, number of runs and failures. One run per case is a smoke test, not a benchmark.
- Avoid words like "yesterday" next to fixed dates: the agent knows the current date and will notice that the files are older.
- Give `--max-cost-usd` some room. When the limit is reached, criteria that were not judged appear as failed and the result is marked `partial`: discard it.
