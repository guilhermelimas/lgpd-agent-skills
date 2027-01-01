# Publicação e descoberta / Publishing and discovery

## GitHub

Create a public repository named `lgpd-agent-skills` (suggested owner: `guilhermelimas`). Extract the ZIP and upload the contents, preserving subdirectories and hidden files. Use the included Apache 2.0 license; do not generate a second LICENSE or README.

Suggested repository description:

> Open-source LGPD privacy engineering skills for AI coding agents. Evidence-based Brazilian data protection audits, consent, logging, cookies, DSAR, retention and LLM privacy. By HOC Guard.

Suggested topics (enter them under the repository's About settings):

`lgpd` · `privacy` · `privacy-engineering` · `privacy-by-design` · `data-protection` · `agent-skills` · `ai-agents` · `coding-agents` · `claude-code` · `codex` · `anpd` · `brazil` · `consent-management` · `dsar` · `llm-privacy` · `open-source` · `security-audit` · `devsecops`

Use `assets/cover.png` for README display (already configured); select an appropriate repository social preview separately in GitHub settings if desired. Keep README, AGENTS.md, llms.txt, catalog.json and CITATION.cff at the repository root.

## Git CLI (recommended)

From inside the extracted project directory:

```bash
git init
git add .
git commit -m "Initial release: LGPD Agent Skills v0.1.0"
git branch -M main
git remote add origin https://github.com/guilhermelimas/lgpd-agent-skills.git
git push -u origin main
```

Review the destination and make sure it is the new repository you own. Use the normal GitHub authentication flow.

Alternatively, use GitHub's Upload files UI. Verify hidden files and all nested directories are present, in particular `.github/workflows/validate.yml`.

## Research and agent discovery

- Publish a tagged release (suggested `v0.1.0`) after verifying the default branch and validation checks. List the skills and limitations in the release notes.
- Keep the bilingual documentation, descriptive title, citation metadata, legal references and catalog current. Researchers should cite the version and commit.
- Prefer reproducible evaluation artifacts: share synthetic fixture revisions, test prompts, model versions, dates and observed failures. Do not report benchmark success without measured results.
- Add a public documentation page or research archive/DOI later if useful; update the canonical repository URL and citation metadata if the owner/name changes.

Search results and agent discovery depend on external indexing and host support; this structure makes the repository discoverable but does not guarantee inclusion or ranking.
