# Contributing

Open an issue or pull request for a practical gap, false positive/negative, regulatory update or evaluation result. Use synthetic examples only. Do not include personal data, secret values or private source code.

- Follow the Agent Skills specification and keep skill body concise, operational and independent of framework.
- Include the legal source URL and distinguish mandatory requirements from guidance/recommendations; specify exceptions.
- Add a synthetic positive case and a negative/control case, noting expected status and evidence.
- Update catalog, both READMEs and llms.txt when adding a skill.
- Run `python3 scripts/validate.py` and `python3 -m unittest discover -s tests -v`.
- For agent evaluations, report model/version, environment, exact prompt, fixture revision, observed result and limitations; don't leak the expected answer into the agent prompt.

Contributions are licensed under Apache-2.0.
