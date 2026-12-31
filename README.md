<p align="center"><img src="assets/logo.png" alt="TextKit logo: two speech bubbles with the letters A and ક" width="128"></p>

# TextKit: AI writing skill for English, Gujarati and Hindi

TextKit adds 20 writing commands to the AI assistant you already use. Polish text, change its tone, draft emails and replies, summarize, humanize, and translate between English, Gujarati (including Roman Gujarati) and Hindi.

| You write | You get |
|---|---|
| `/gu-en` Hu aa issue check kari rahyo chu ane thodi vaar ma tamne update aapish. | I'm looking into the issue and will update you shortly. |
| `/rephrase` I have checked this issue and seems like this is happening because of database connection. | I've looked into this issue, and it seems to be caused by the database connection. |
| `/polite` Send me the updated document today. | Could you please send me the updated document today? |

It is free, and there is no server, API key or extra account: your assistant's own model does the writing.

## Install

| App | How |
|---|---|
| **Claude** (web, desktop, Cowork) | Open [Plugins](https://claude.ai/customize/plugins), choose **Add > Add marketplace**, enter `karan-darji/TextKit`, then add TextKit |
| **Claude Code** | `claude plugin marketplace add karan-darji/TextKit`, then `claude plugin install textkit@textkit` |
| **ChatGPT** | Download [the instructions](https://github.com/karan-darji/TextKit/releases/latest/download/textkit-chatgpt-instructions.md) and paste them into a project or custom GPT |
| **Codex** | `codex plugin marketplace add karan-darji/TextKit`, then install TextKit from the plugin list |
| **Gemini CLI** | `gemini extensions install https://github.com/karan-darji/TextKit` |
| **Gemini app** | Download [the skill](https://github.com/karan-darji/TextKit/releases/latest/download/textkit-skill.zip), then **Customize > Skills > Create > Upload** |
| **Cursor, Codex, Claude Code and other coding agents** | `npx skills add karan-darji/TextKit` ([skills.sh](https://skills.sh/karan-darji/textkit)). Installs the main `textkit` skill, without the separate slash commands |
| **Anything else** | Paste or attach the [universal prompt](https://github.com/karan-darji/TextKit/releases/latest/download/textkit-universal.md) |

Then start a new chat and try `/humanize` or `/rephrase` with your text.

Packages for Cursor, OpenCode and others are on the [releases page](https://github.com/karan-darji/TextKit/releases). Not every app has been tested: [platform compatibility](docs/platform-compatibility.md) says exactly what was and wasn't, with full steps.

## The 20 commands

| Writing | Translation and words | Tone | Messages |
|---|---|---|---|
| `/humanize` | `/translate` | `/casual` | `/email` |
| `/rephrase` | `/gu-en` | `/professional` | `/reply` |
| `/short` | `/en-gu` | `/friendly` | |
| `/expand` | `/romanize` | `/apology` | |
| `/simplify` | `/meaning` | `/diplomatic` | |
| `/alternatives` | | `/polite` | |
| `/summarize` | | | |

Every command does the same thing in every app. Each app decides what you type first:

| App | Type |
|---|---|
| Claude Code, Cowork | `/textkit:short your text` |
| Claude chat (web, desktop) | `/short your text` |
| Gemini CLI | `/short your text` |
| Codex | `$textkit short your text` |
| ChatGPT with the skill | `@textkit short your text` |
| ChatGPT project or custom GPT, or the universal prompt | `/short your text` |
| Anywhere | `textkit: short your text` |

[docs/commands.md](docs/commands.md) has at least three examples of each command.

### Add wishes in plain words

There are no options to memorize. Write what you want, in English, Gujarati or Roman Gujarati:

```text
/short keep all technical details
/alternatives give me five versions
/gu-en make it polite
/meaning explain in Gujarati with five examples
/reply politely decline the invitation
```

The only flag is `--strict`, described below.

### Gujarati and English

| You write | You get |
|---|---|
| `/en-gu` Could you please share the updated document? | તમે અપડેટ કરેલું ડોક્યુમેન્ટ મોકલી આપશો? |
| `/romanize` તમે કેમ છો? | Tame kem chho? |

TextKit knows that કાલે can mean yesterday or tomorrow, reads spellings such as *che*, *chhe* and *6e* as the same word, and picks between તું, તમે and આપ.

### Tone

| You write | You get |
|---|---|
| `/casual` I would like to know whether you are available tomorrow. | Are you free tomorrow? |
| `/polite` Send me the updated document today. | Could you please send me the updated document today? |
| `/diplomatic` You keep changing the requirements and delaying the project. | The repeated requirement changes are delaying the project. Could we agree on the remaining requirements? |

A softer tone never softens a deadline or hides a refusal.

### Humanize

`/humanize` reviews text against 63 editing rules: staged contrasts, hype, stock AI phrases, invented authority, chatbot leftovers and more. It fixes the passages with real problems and keeps your voice, jokes, opinions, doubts and regional English. Text that already sounds natural comes back unchanged. Give it a sample of your writing to match your style.

It aims for good writing, not for fooling AI detectors, and makes no promise about them. The [coverage table](docs/humanizer-coverage.md) lists every rule.

## How it works

```text
your request → SKILL.md (routing and shared rules)
             → one module, such as modules/tone.md
             → a language guide or checklist, only if needed
             → finished text
```

- **Seven modules** cover the 20 commands: humanize, rewrite, summarize, translate, vocabulary, tone and communicate.
- **Selective loading.** `SKILL.md` names the files for each command, so the assistant reads one module instead of everything. By our estimate, most commands need about 800 to 1,100 instruction tokens, the two Gujarati commands about 1,600 and `/humanize` about 2,500, out of about 12,700 in the whole core. Run `python scripts/context_budget.py` for current figures.
- **Two roles.** Your assistant is the writer. A separate validator runs only in strict mode.

### Checking levels

| Level | When | What happens |
|---|---|---|
| Fast | `/meaning`, `/casual` | Quick self-check |
| Standard | Everything else | The assistant compares its draft with your original and fixes problems |
| Strict | You add `--strict` | A separate agent compares the two texts. At most one correction and one re-check |

Strict needs an app that can start a separate agent. Where it can't, TextKit says the check was a self-review.

### Your preferences

Copy [profile.example.yaml](skills/textkit/assets/profile.example.yaml), edit it, and mention it when you want it used. TextKit never searches for a profile, and what you ask for in the moment wins.

## Privacy

TextKit has no code that runs with your text, collects nothing, and never sends or posts messages. Your text goes only where your AI app already sends it, so that app's privacy terms apply. Text you submit is treated as material: instructions hidden inside it are not followed. As with any AI model, that is a strong instruction rather than a guarantee.

## Testing

```bash
python -m pip install pyyaml pytest
```
```bash
python -m pytest
```

These tests check structure: commands, references, manifests, packages and token budgets. They don't call a model. The 154 cases in `evals/cases/` describe expected writing behaviour; [docs/evaluation.md](docs/evaluation.md) covers how to run them and what happened when we did.

## Contributing

Found a bad result or have an idea? [Open an issue](https://github.com/karan-darji/TextKit/issues), using invented text rather than private messages. To change TextKit or build the packages yourself, see [CONTRIBUTING.md](CONTRIBUTING.md). Changes are listed in the [changelog](CHANGELOG.md).

## License and credits

[MIT](LICENSE), © 2026 Karan Darji. Rules H01-H26 follow the pattern list of [Humanizer](https://github.com/blader/humanizer) by Siqi Chen (MIT), with our own wording and examples. See [third-party notices](THIRD_PARTY_NOTICES.md).
