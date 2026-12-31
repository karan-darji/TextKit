# Contributing

Edit the sources, never the generated files:

| To change | Edit |
|---|---|
| A command's name, module or description | `config/commands.yaml` |
| How an operation behaves | `skills/textkit/modules/` |
| A humanizer rule | `config/humanizer-rules.yaml` and its line in `skills/textkit/references/humanizer-checklist.md` |
| Rules shared by every operation | `skills/textkit/SKILL.md`, except the routing table |
| A platform package, plugin manifest or command wrapper | `scripts/build.py` |

Generated: the routing table in `SKILL.md`, `humanizer-examples.md`, the table in `docs/humanizer-coverage.md`, and everything in `dist/`. These root files are generated too, and are committed so that apps can install from the repository:

| Path | For |
|---|---|
| `.claude-plugin/` | Claude Code plugin and marketplace |
| `plugin.json`, `.codex-plugin/`, `.agents/plugins/` | Codex: portable manifest, Codex settings, marketplace |
| `.cursor-plugin/` | Cursor |
| `gemini-extension.json` | Gemini CLI |
| `commands/` | Slash commands: `.md` for Claude Code, `.toml` for Gemini CLI |
| `adapters/` | The validator agent for Claude Code and Cursor |

Do not add a root `agents/` folder. Claude Code and Gemini CLI both read it but need different formats.

```bash
python -m pip install pyyaml pytest
```
```bash
python scripts/build.py
```
```bash
python -m pytest
```

- The 20 commands and seven modules are fixed. New abilities belong in plain-language wishes.
- Every instruction costs tokens on each use. Cut something before adding something, and check `python scripts/context_budget.py`.
- For a behaviour change, add or update a case in `evals/cases/` and try it on a real model. Say which model you used.
- For a release, raise the version in `config/commands.yaml`, `SKILL.md` and `pyproject.toml`, add it to `CHANGELOG.md`, rebuild, and push a matching tag such as `v1.0.1`. GitHub then builds and publishes the packages.
- Use invented text in cases and examples. Never include real messages, names or profiles.
- Check platform formats against official documentation and record what you tested in `docs/platform-compatibility.md`.
