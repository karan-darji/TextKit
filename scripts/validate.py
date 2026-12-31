"""Static checks for the repository. Says nothing about how a model behaves."""
from __future__ import annotations

import re
import sys

from common import (ROOT, SKILL, cases, config, files_for, is_private, routing_table, rules,
                    runtime_files, split_frontmatter)

COMMANDS = ("humanize rephrase short expand simplify alternatives summarize translate gu-en en-gu "
            "romanize meaning casual professional friendly apology diplomatic polite email reply").split()
MODULES = {"humanize", "rewrite", "summarize", "translate", "vocabulary", "tone", "communicate"}
PATH = re.compile(r"\b((?:modules|references|agents|assets)/[\w.-]+\.(?:md|yaml))\b")
LINK = re.compile(r"\]\((?!https?:|#|mailto:)([^)\s#]+)")
PLACEHOLDER = re.compile(r"\b(TODO|FIXME|TBD|XXX)\b")


def check() -> list[str]:
    errors: list[str] = []
    need = lambda ok, msg: errors.append(msg) if not ok else None
    cfg = config()
    names = [c["name"] for c in cfg["commands"]]
    need(sorted(names) == sorted(COMMANDS), "commands.yaml must hold exactly the 20 public commands, once each")
    need(set(cfg["modules"]) == MODULES and len(cfg["modules"]) == 7, "exactly seven modules are allowed")
    need({p.stem for p in (SKILL / "modules").glob("*.md")} == MODULES, "module files do not match the seven modules")
    need({p.stem for p in (SKILL / "agents").glob("*.md")} == {"writer", "validator"}, "agents must be writer and validator")
    for c in cfg["commands"]:
        need(c["module"] in MODULES, f"{c['name']}: unknown module")
        need(c["group"] in cfg["groups"], f"{c['name']}: unknown group")
        need(c["validation"] in ("fast", "standard"), f"{c['name']}: strict must stay opt-in")
        for f in files_for(c):
            need((SKILL / f).is_file(), f"{c['name']}: missing {f}")
    policy = cfg["validation_policy"]
    need((policy["max_corrections"], policy["max_model_calls"], policy["max_validator_calls"]) == (1, 4, 2),
         "validation limits changed")

    skill = (SKILL / "SKILL.md").read_text(encoding="utf-8")
    meta, body = split_frontmatter(skill)
    need(meta["name"] == SKILL.name, "skill name must match its folder")
    need(0 < len(meta["description"]) <= 1024, "skill description must be 1-1024 characters")
    need(meta["metadata"]["version"] == cfg["version"], "SKILL.md and commands.yaml versions differ")
    need(routing_table(cfg) in body, "SKILL.md routing table is stale: run python scripts/build.py")

    runtime = runtime_files()
    for name, text in runtime.items():
        need(text.strip(), f"empty file: {name}")
        for ref in PATH.findall(text):
            need((SKILL / ref).is_file(), f"{name}: broken reference {ref}")

    ids = [r["id"] for r in rules()]
    need(ids == [f"H{i:02}" for i in range(1, len(ids) + 1)] and len(ids) >= 60, "rule IDs must run H01, H02, ...")
    need([r["reference"] for r in rules()[:26]] == list(range(1, 27)), "H01-H26 must map to reference patterns 1-26")
    listed = re.findall(r"\*\*(H\d\d)\*\*", runtime["references/humanizer-checklist.md"])
    need(sorted(listed) == ids, f"checklist must define every rule once; off: {sorted(set(ids) ^ set(listed))}")
    for r in rules():
        for field in ("name", "detect", "why", "before", "after", "keep"):
            need(r.get(field), f"{r['id']}: missing {field}")

    all_cases = cases()
    case_ids = [c["id"] for c in all_cases]
    need(len(case_ids) == len(set(case_ids)), "duplicate evaluation IDs")
    need(len(all_cases) >= 120, f"only {len(all_cases)} evaluation cases")
    for c in all_cases:
        need(c.get("command") in COMMANDS, f"{c['id']}: unknown command")
        need(c.get("input") and c.get("expected"), f"{c['id']}: needs input and expected")
        need(set(c.get("rules", [])) <= set(ids), f"{c['id']}: unknown rule")
    for name in COMMANDS:
        need(sum(c["command"] == name for c in all_cases) >= 3, f"{name}: fewer than three cases")
    covered = {r for c in all_cases for r in c.get("rules", [])}
    need(covered >= set(ids), f"rules without a case: {sorted(set(ids) - covered)}")

    skip = {".venv", "dist", ".git", "node_modules", ".pytest_cache"}
    for path in ROOT.rglob("*"):
        rel = path.relative_to(ROOT)
        if not path.is_file() or skip & set(rel.parts) or path.suffix not in {".md", ".py", ".yaml"}:
            continue
        text = path.read_text(encoding="utf-8")
        if rel.name not in {"PROJECT_SPEC.md", "validate.py"}:
            need(not PLACEHOLDER.search(text), f"{rel}: unfinished marker")
        if path.suffix == ".md" and rel.name != "PROJECT_SPEC.md":
            for link in LINK.findall(re.sub(r"```.*?```", "", text, flags=re.S)):
                need((path.parent / link).exists(), f"{rel}: broken link {link}")
    need(not any(is_private(n) for n in runtime), "private file in the runtime core")
    return errors


if __name__ == "__main__":
    problems = check()
    print("\n".join(f"ERROR {p}" for p in problems) or "Static validation passed. Model behaviour is not covered by this check.")
    sys.exit(bool(problems))
