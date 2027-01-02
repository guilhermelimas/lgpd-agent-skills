# Publicação e descoberta / Publishing and discovery

## Releasing a version

1. Work on a branch and open a pull request. The `Validate skills` workflow must pass.
2. Set the same version in `.claude-plugin/plugin.json`, `catalog.json` and `CITATION.cff`. The validator rejects a mismatch. Claude Code users receive an update only when the plugin version changes.
3. Run `python3 scripts/validate.py`, `python3 -m unittest discover -s tests -v` and, with Claude Code installed, `claude plugin validate . --strict`.
4. If a skill changed, run its [eval cases](../evals/README.md), and `scripts/eval_triggers.py` if its description changed, and report model, date and observed failures in the release notes.
5. Merge, then publish a tagged release from `main` (for example `v0.2.0`), listing changes and limitations.

The plugin name (`lgpd`) and the marketplace name (`hocguard`) are part of the install command. Do not rename them.

## Research and agent discovery

- Keep the bilingual documentation, descriptive title, citation metadata, legal references and catalog current. Researchers should cite the version and commit.
- Prefer reproducible evaluation artifacts: share synthetic fixture revisions, test prompts, model versions, dates and observed failures. Do not report benchmark success without measured results.
- Add a public documentation page or research archive/DOI later if useful; update the canonical repository URL and citation metadata if the owner/name changes.

Search results and agent discovery depend on external indexing and host support; this structure makes the repository discoverable but does not guarantee inclusion or ranking.
