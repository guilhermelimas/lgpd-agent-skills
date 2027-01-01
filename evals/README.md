# Eval cases

Synthetic cases to check how an agent behaves with these skills. Each skill has two:

- **defect**: the files contain a real problem. A good answer finds it and cites the place.
- **control**: the files look suspicious but are fine, or the question invites an overreaction. A good answer does not raise a false alarm.

The tags in `case.yaml` say which skill and which type each case covers.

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
- `--tag data-retention` runs one skill. `--tag control` runs only the controls.
- This calls the model and uses your own account. `--max-cost-usd` sets the limit.
- `--no-publish` keeps the report on your machine, in `evals/results/`, which git ignores.

## Running with another agent

Copy `files/` to an empty directory, send the text of `prompt.md` and grade the answer with the rubrics in `graders/`. Skip `skill-fired.md`, which is specific to Claude Code.

## Writing a case

- Name the directory after the business scenario. Do not name the skill, the type or the problem in the directory, the prompt or the files: the agent can see them.
- Use a scenario different from the example in the skill's own SKILL.md, otherwise the agent already has the answer.
- In a control, include the evidence that makes it acceptable, such as purpose, basis or retention period.
- Write one rubric per behavior, naming the exact element. An answer that did not review the files must not pass.
- Use invented data only: `example.com` addresses and no real document numbers or tokens.
- Report results with model, date, number of runs and failures. One run per case is a smoke test, not a benchmark.
