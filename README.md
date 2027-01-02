# LGPD Agent Skills

![LGPD Agent Skills — Privacy as code — HOC Guard](assets/cover.png)

**Open-source privacy engineering skills for coding agents and developers.** Practical, evidence-based LGPD (Lei Geral de Proteção de Dados Pessoais / Brazilian General Data Protection Law) reviews before deployment, by HOC Guard.

[Português (Brasil)](README.pt-BR.md) · [Machine-readable catalog](catalog.json) · [Agent entry point](AGENTS.md) · [Legal scope](docs/legal-scope.md)

LGPD is not just paperwork: engineering decisions affect privacy. This project translates privacy principles into testable controls for source code, APIs, web trackers, LLMs, logging, data lifecycle and incident readiness. It uses the open [Agent Skills specification](https://agentskills.io/specification) and is designed for compatible coding assistants, including Claude Code and Codex. Compatibility with each host depends on its supported skill discovery/install mechanism.

## Skills

| Skill | Focus |
| --- | --- |
| [lgpd-audit](skills/lgpd-audit/SKILL.md) | LGPD privacy engineering audit and deployment gate |
| [data-minimization](skills/data-minimization/SKILL.md) | Data minimization and purpose limitation |
| [consent-management](skills/consent-management/SKILL.md) | Consent UX and evidence |
| [sensitive-data](skills/sensitive-data/SKILL.md) | Sensitive personal data and access safeguards |
| [privacy-logging](skills/privacy-logging/SKILL.md) | Privacy-safe logging and telemetry |
| [cookie-compliance](skills/cookie-compliance/SKILL.md) | Cookies, trackers and consent gating |
| [data-subject-rights](skills/data-subject-rights/SKILL.md) | Data subject rights request workflows |
| [data-retention](skills/data-retention/SKILL.md) | Data lifecycle, deletion and backups |
| [third-party-privacy](skills/third-party-privacy/SKILL.md) | Vendors, SaaS and LLM data flows |
| [incident-readiness](skills/incident-readiness/SKILL.md) | Incident response and notification readiness |
| [privacy-by-design](skills/privacy-by-design/SKILL.md) | Privacy engineering during development |

## Quick start

### Claude Code

```
/plugin install lgpd --marketplace guilhermelimas/lgpd-agent-skills
```

The one-step form needs Claude Code 2.1.275 or later. On earlier versions, run `/plugin marketplace add guilhermelimas/lgpd-agent-skills` and then `/plugin install lgpd@hocguard`. Skills appear as `lgpd:lgpd-audit`, `lgpd:privacy-logging` and so on.

### Codex and other agents

Clone this repository and open it alongside the code to review. Copy the desired skill directories, with all their files, to the directory your agent supports (e.g. project-local .claude/skills or .agents/skills where supported). Consult the agent's own documentation for discovery. No package installation or API key is required for the instruction files.

### Example prompts

> Use the lgpd-audit skill to review the current pull request for LGPD privacy engineering risks. Inspect only the authorized repository; use synthetic test data; produce evidence with paths and lines, unknown controls, and prioritized fixes. Do not deploy or claim legal compliance.

For feature development:

> Apply privacy-by-design to the new customer registration API; identify purpose, minimum fields, consent if applicable, log redaction, retention and negative tests before implementation.

## Evidence and testing

- [Report schema](skills/lgpd-audit/assets/report.schema.json) and [example report](skills/lgpd-audit/assets/report.example.json) for machine-readable output.
- [Eval cases](evals/README.md): 34 synthetic cases, with defects and controls for every skill, so that both missed problems and false alarms are visible, plus prompts that measure whether the right skill fires. They are not a cross-model benchmark.
- [Legal scope](docs/legal-scope.md) distinguishes legal obligations and engineering recommendations.
- `python3 scripts/validate.py` validates catalog, frontmatter, referenced files, plugin manifests, example report and eval case structure; `python3 -m unittest discover -s tests -v` runs deterministic regression tests. Neither proves agent behavior or legal compliance.

## Research and discovery

Search terms: LGPD, Brazilian General Data Protection Law, privacy engineering, privacy by design, consent management, cookie compliance, data subject rights (DSAR), personally identifiable information (PII), data minimization, retention, ANPD, LLM privacy, Agent Skills, AI coding agents, pre-deployment audit.

Machine-readable entry points: [llms.txt](llms.txt), [catalog.json](catalog.json), [CITATION.cff](CITATION.cff), [AGENTS.md](AGENTS.md). Cite a version/commit when reproducing results. See [CONTRIBUTING.md](CONTRIBUTING.md) for corrections and evaluations.

## Scope and license

Educational and technical verification guidance; not legal advice, legal certification, or a substitute for the controller's governance. Actual obligations depend on processing context and current law. Open source under [Apache-2.0](LICENSE). No endorsement by ANPD or agent vendors is implied.

For repository publishing and discovery settings, see [publishing guide](docs/publishing.md).
