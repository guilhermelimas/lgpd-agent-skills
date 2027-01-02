# Contributing

Open an issue or pull request for a practical gap, false positive/negative, regulatory update or evaluation result. Use synthetic examples only. Do not include personal data, secret values or private source code.

- Follow the Agent Skills specification and keep skill body concise, operational and independent of framework.
- Include the legal source URL and distinguish mandatory requirements from guidance/recommendations; specify exceptions.
- Add one case with a defect, one control case and one cross-file case under `evals/`, following [evals/README.md](evals/README.md).
- Keep the `description` under 400 characters and equal in `SKILL.md` and `catalog.json`. Add prompts to `evals/triggers.json` and measure it with `scripts/eval_triggers.py`.
- Update catalog, both READMEs and llms.txt when adding a skill. A skill may only cite files inside its own folder, because people copy folders one by one.
- Run `python3 scripts/validate.py` and `python3 -m unittest discover -s tests -v`.
- For agent evaluations, report model/version, environment, exact prompt, fixture revision, observed result and limitations; don't leak the expected answer into the agent prompt.

Contributions are licensed under Apache-2.0.
