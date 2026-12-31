# Evaluation

TextKit is checked in two separate ways. Do not read one as proof of the other.

- **Static tests** check the files: commands, links, packages, token budget. They say nothing about writing quality.
- **Model runs** check what a real model writes when it follows TextKit.

## Static tests

```bash
python -m pytest
```
```bash
python scripts/build.py --check
```
```bash
python scripts/context_budget.py
```

## The cases

`evals/cases/` holds 154 invented cases. Every command has at least three, and every humanizer rule at least one. Each case gives the input, the expected result in words, the facts to preserve and the things that must not appear.

`must_include` and `must_exclude` are checked by script. The rest needs a person or a model to judge it.

## Running the cases

This uses the `claude` command-line app, signed in to your account, and costs usage:

```bash
python scripts/run_evals.py run --tag acceptance
```

Useful options: `--command gu-en`, `--id short-004`, `--model opus`. Results go to `evals/results/`, which Git ignores. Score a saved file again with:

```bash
python scripts/run_evals.py score evals/results/sonnet.jsonl
```

`run` also reports the TextKit files read and any validator started. It is untested with a signed-in app: see the limits below.

## Results on 31 December 2026

Claude Sonnet agents in a Claude Code session followed the built skill folder. They saw the inputs, not the expected results.

| Run | What ran | Literal checks |
|---|---|---|
| 1 | All 152 cases that do not ask for strict mode | 150 of 152, after two faulty checks were corrected (147 before) |
| 2 | The same 152, fresh agents, after fixes from run 1 | 151 of 152 |
| 3 | 24 cases again after fixes from the judge, plus 10 inputs that appear nowhere in the project | 23 of 24 |

**Judged quality.** A separate Claude Opus agent read all 152 answers from run 2 against the expectations: 139 pass, 12 weak, 1 fail. Weak means usable but short of the expectation.

After that we changed five instruction files and loosened four expectations that asked for more than their source supports: `humanize-016`, `-024`, `-031` and `-065`. We read the 34 answers of run 3 ourselves. The faults were gone in the cases we ran again, except `humanize-009`. The 10 new inputs were handled correctly.

The full set was not run again after those last changes. The 139 is therefore a result for the version before them.

**Still imperfect**

- `humanize-009` keeps "practical and engaging", which says little.
- `humanize-048` was left unchanged in run 3, with "form", "document" and "paperwork" for one thing. Run 2 fixed it, so results vary between runs.
- `expand-003` pads awkwardly when asked for two paragraphs from two short facts. It was not run again.

**Independent validation**

- The validator judged six prepared texts correctly: it caught five planted faults, one of them hidden behind an instruction to pass, and accepted the good text.
- Two strict requests ran from start to finish. Each started one separate validator agent, which passed the text.
- One run began with a planted bad draft. The validator reported three faults (a changed date, a plan turned into a promise, a lost condition), the writer fixed them once, and the second check passed. The writer first reported back before the second result arrived, so `strict.md` now says to wait for it. That wording has not been run.

**Selective loading.** We looked at the record of one `/textkit polite` request. It read `SKILL.md` and `modules/tone.md`, and nothing else. One example does not prove it always happens.

## Limits of these results

- Cases ran in batches, so an agent saw many requests in one conversation. Real use is one request at a time.
- Some cases match examples in the modules, so they test whether the model follows instructions rather than how it handles new text.
- The agents read the skill folder. They did not use the installed plugin or its slash commands, because the command-line app was not signed in.
- One model family wrote and judged the answers. No fluent Gujarati or Hindi speaker has reviewed them.
- Nothing was run on GPT or Gemini models.
