"""Report how many instruction tokens each operation needs. Figures are estimates."""
from __future__ import annotations

import sys

from common import config, estimate_tokens, files_for, runtime_files, split_frontmatter

# Upper bounds that keep growth visible. A failure means: trim, or justify raising the bound.
LIMITS = {"SKILL.md body": 700, "ordinary operation": 1500, "gu-en": 2200, "en-gu": 2200, "humanize": 3400}


def report() -> dict:
    files = runtime_files()
    size = {name: estimate_tokens(text) for name, text in files.items()}
    meta, body = split_frontmatter(files["SKILL.md"])
    entry = estimate_tokens(body)
    ops = {c["name"]: entry + sum(size[f] for f in files_for(c)) for c in config()["commands"]}
    over = [n for n, t in ops.items() if t > LIMITS.get(n, LIMITS["ordinary operation"])]
    if entry > LIMITS["SKILL.md body"]:
        over.append("SKILL.md body")
    return {
        "method": "estimate: ASCII characters / 4 + other characters / 1.5; not a real tokenizer",
        "always_in_context": estimate_tokens(f"{meta['name']}: {meta['description']}"),
        "skill_body": entry,
        "files": size,
        "operations": ops,
        "conditional": {
            "strict (host model)": size["references/strict.md"],
            "strict (validator)": size["agents/validator.md"],
            "file editing": size["references/file-editing.md"],
            "hindi": size["references/hindi.md"],
            "gujarati": size["references/gujarati.md"],
        },
        "whole_core": sum(size.values()),
        "over_limit": over,
    }


if __name__ == "__main__":
    r = report()
    print(f"Instruction tokens ({r['method']})\n")
    print(f"{'In context before use (name + description)':45}{r['always_in_context']:>7}")
    print(f"{'SKILL.md body':45}{r['skill_body']:>7}\n")
    for name, tokens in r["operations"].items():
        print(f"  {name:43}{tokens:>7}")
    print("\nAdded only when needed")
    for name, tokens in r["conditional"].items():
        print(f"  {name:43}{tokens:>7}")
    print(f"\n{'Whole core, never loaded at once':45}{r['whole_core']:>7}")
    if r["over_limit"]:
        print("OVER LIMIT:", ", ".join(r["over_limit"]))
    sys.exit(bool(r["over_limit"]))
