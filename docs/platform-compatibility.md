# Platform compatibility

Checked on 31 December 2026 against official documentation. Behaviour differs between apps, and a format that matches the documentation can still fail in the app.

- **Tested**: we ran it. The text says how far the test went.
- **Untested**: built to the official documentation, but the app was not available to us.
- **No**: not supported, or not provided by TextKit.

## Comparison

| | Native slash commands | Text-interpreted commands | Skill discovery | Selective loading | Separate validator agent | Self-review |
|---|---|---|---|---|---|---|
| Claude Code (plugin) | `/textkit:rephrase`; registration tested | Yes | Installation tested | Yes, by the model; not observed in this app | Included; registration tested | Yes |
| Claude Code (standalone) | `/rephrase` and `/textkit rephrase`; untested | Yes | Untested | As above | Included; untested | Yes |
| Claude Desktop, Cowork, claude.ai | Chat: `/rephrase`; Cowork: `/textkit:rephrase`. `/humanize` reported working in web chat; the rest untested | Yes | Untested | Depends on the app; untested | Unverified | Yes |
| ChatGPT skill | No; pick the skill with `@` | Yes | Untested | Documented; untested | Unverified for skills | Yes |
| ChatGPT custom GPT or project | No | Yes | No | No; the instructions are always loaded | No | Yes |
| Codex | No; `$textkit rephrase` | Yes | Untested | Documented; untested | Documented for skills that request it; untested | Yes |
| Gemini CLI | `/rephrase`, `/textkit`; untested | Yes | Untested | Documented; untested | Included; a preview feature, untested | Yes |
| Gemini app | Pick the skill with `/`; untested | Yes | Untested | Unverified | Unverified | Yes |
| Cursor | `/textkit rephrase`; untested | Yes | Untested | Documented; untested | Included; untested | Yes |
| OpenCode | No (see below) | Yes, or `@textkit rephrase` | Tested | Documented; untested | Agent registration tested | Yes |
| Universal prompt | No | Yes | No | No; the whole file is loaded | No | Yes |

"Selective loading" always means the instructions tell the model which files to read. No app enforces it.

## What we tested

- **Claude Code 2.1.358, plugin package.** `claude plugin validate --strict` passed. In a separate, empty configuration folder, the marketplace was added and the plugin installed; `claude plugin details` listed all 20 commands, the `textkit` skill and the validator agent. We could not run the commands with a model there, because that command-line app was not signed in.
- **Claude Code 2.1.358, the repository itself.** The same installation worked from a copy of the repository, with the 20 commands, the skill and the validator listed. Validation passes with one harmless warning: `CLAUDE.md`, which is for developers, is not loaded by the plugin.
- **OpenCode 2.5.1.** `opencode debug agents` listed `textkit-validator` with its restrictions, and its local server listed the `textkit` skill. No model was run.
- **The skill itself.** Claude Sonnet agents followed the built skill folder in a Claude Code session. See [evaluation.md](evaluation.md).

- **Claude web chat.** The author installed the plugin from GitHub and confirmed that `/humanize` works. See [below](#claude-desktop-cowork-and-claudeai).

Nothing else was run. That includes ChatGPT, Codex, Gemini CLI, the Gemini app, Cursor, Claude Desktop and Cowork.

## Installing from the repository

The root holds plugin files for Claude Code, Codex, Cursor and Gemini CLI, so they can install TextKit from GitHub or a local copy. The [README](../README.md#install) has the commands. Only Claude Code was tested this way, from a local copy.

- **Gemini CLI:** this route has no dedicated validator, so strict mode asks for a general subagent. `textkit-gemini.zip` includes one.
- **Cursor:** this route gives the skill and the validator, without separate slash commands. Source: [plugin reference](https://docs.grok.com/build/agents-window/reference/plugins.md).

## Claude Code

Plugin, with updates and a prefix:

```bash
unzip dist/textkit-claude-plugin.zip -d ~/textkit
```
```bash
claude plugin marketplace add ~/textkit
```
```bash
claude plugin install textkit@textkit
```

Then use `/textkit:rephrase your text`, or `/textkit:textkit` for the overview. To try it for one session without installing:

```bash
claude --plugin-dir ~/textkit
```

Standalone, for commands without a prefix (`/rephrase`). This adds files to your personal Claude folder, so first check that you have no commands with the same names:

```bash
unzip -n dist/textkit-claude-standalone.zip -d ~/.claude
```

Claude sees the 20 command descriptions as well as the skill's. Each one says to use it only when the user types that command.

## Claude Desktop, Cowork and claude.ai

1. Turn on code execution and file creation in **Settings > Capabilities**.
2. Open [Plugins](https://claude.ai/customize/plugins), choose **Add > Add marketplace** and enter `karan-darji/TextKit`, then add TextKit. Or choose **Add > Upload plugin** and pick `textkit-claude-plugin.zip`.
3. Type `/` in a new chat and pick a command such as `humanize`, or ask in plain words: "Use TextKit to translate this into Gujarati."

Chat loads a plugin command as a skill, so Claude has to be able to open it. That is why the commands do not use `disable-model-invocation`: with it, a typed `/humanize` was reported in web chat as not installed. After it was removed, the author confirmed that `/humanize` works there. The other 19 commands and the desktop app were not checked separately.

Sources: [Plugins](https://claude.com/docs/plugins/overview), [platform support](https://claude.com/docs/plugins/platform-support).

## ChatGPT

- **Skill.** On eligible Business, Enterprise, Healthcare and Edu workspaces: **Plugins > Skills > Add > Upload from your computer**, then `textkit-skill.zip`. The help page does not state the accepted file format. Source: [Skills in ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt).
- **Custom GPT or project.** Paste `textkit-chatgpt-instructions.md` into the instructions (it is kept under 8,000 characters) and attach `textkit-universal.md` as a file. Commands such as `/rephrase` are ordinary text there.

## Codex

```bash
unzip dist/textkit-codex.zip -d ~/textkit-codex
```
```bash
codex plugin marketplace add ~/textkit-codex
```

Then install TextKit from the plugin list. For the skill alone, unzip `textkit-skill.zip` into `~/.agents/skills/` or a repository's `.agents/skills/`. Use `$textkit rephrase your text`: since version 0.176.0 the Codex CLI hides skill descriptions from the model by default, so name the skill.

For a dedicated validator, copy `optional/codex-agents/textkit-validator.toml` to `~/.codex/agents/`. Without it, strict mode asks for a general subagent. Sources: [skills](https://learn.chatgpt.com/docs/build-skills.md), [plugins](https://developers.openai.com/plugins/build/plugins.md), [subagents](https://learn.chatgpt.com/docs/agent-configuration/subagents.md).

## Gemini CLI

```bash
unzip dist/textkit-gemini.zip -d ~/textkit-gemini/textkit
```
```bash
gemini extensions link ~/textkit-gemini/textkit
```

Restart Gemini CLI, then use `/rephrase your text`. It asks for permission the first time it opens the skill. Sources: [extensions](https://github.com/google-gemini/gemini-cli/blob/main/docs/extensions/reference.md), [commands](https://github.com/google-gemini/gemini-cli/blob/main/docs/cli/custom-commands.md), [skills](https://github.com/google-gemini/gemini-cli/blob/main/docs/cli/skills.md).

## Gemini app

On gemini.google.com, open **Customize > Skills > Create > Upload** and choose `textkit-skill.zip`. If it is refused, unzip it and choose the `textkit` folder. You must be 18 or over. Without skills, paste `textkit-gemini-instructions.md` at the start of a chat. Source: [Skills in Gemini Apps](https://support.google.com/gemini/answer/17094296?hl=en).

## Cursor

Unzip `textkit-cursor.zip` into your project. It adds `.cursor/skills/textkit/` and `.cursor/agents/textkit-validator.md`. Use `/textkit rephrase your text`. On the day we checked, Cursor's documentation address redirected to "Grok Build" documentation, which still describes these folders. Source: [skills](https://cursor.com/docs/skills.md).

## OpenCode

Unzip `textkit-opencode.zip` into your project, then write `@textkit rephrase your text`.

TextKit ships no OpenCode slash commands on purpose. OpenCode inserts arguments into a command and then runs any shell blocks in the result, so text you paste could run as a command. Source: [commands](https://opencode.ai/docs/commands/), [skills](https://opencode.ai/docs/skills/).

## Anywhere else

Paste `textkit-universal.md` into a chat or attach it, then write `textkit: rephrase` and your text. For apps that support [Agent Skills](https://agentskills.io/specification), unzip `textkit-skill.zip` into the app's skills folder.
