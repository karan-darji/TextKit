"""Shared helpers for TextKit's development tools. Not part of the runtime packages."""
from __future__ import annotations

import re
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
SKILL = ROOT / "skills" / "textkit"
DIST = ROOT / "dist"
TABLE_HEAD = "| Operation | Read |\n|---|---|\n"
PRIVATE = re.compile(r"(^|/)(profiles/|[^/]*profile[^/]*\.ya?ml$|\.env)", re.I)
PUBLIC_PROFILE = "assets/profile.example.yaml"


def load_yaml(path: Path):
    return yaml.safe_load(path.read_text(encoding="utf-8"))


def config() -> dict:
    return load_yaml(ROOT / "config" / "commands.yaml")


def rules() -> list[dict]:
    return load_yaml(ROOT / "config" / "humanizer-rules.yaml")["rules"]


def cases() -> list[dict]:
    found = []
    for path in sorted((ROOT / "evals" / "cases").glob("*.yaml")):
        for case in load_yaml(path):
            found.append({**case, "file": path.name})
    return found


def files_for(command: dict) -> list[str]:
    """Files a command always reads, relative to the skill root."""
    return [f"modules/{command['module']}.md"] + [
        f"references/{name}.md" for name in command.get("references", [])
    ]


def routing_table(cfg: dict) -> str:
    rows: dict[tuple[str, ...], list[str]] = {}
    for command in cfg["commands"]:
        rows.setdefault(tuple(files_for(command)), []).append(command["name"])
    return TABLE_HEAD + "".join(
        f"| {', '.join(names)} | {', '.join(f'`{f}`' for f in files)} |\n"
        for files, names in rows.items()
    )


def split_frontmatter(text: str) -> tuple[dict, str]:
    match = re.match(r"---\n(.*?)\n---\n(.*)", text, re.S)
    if not match:
        raise ValueError("missing YAML frontmatter")
    return yaml.safe_load(match.group(1)), match.group(2)


def estimate_tokens(text: str) -> int:
    """Rough estimate, not a tokenizer: 4 ASCII characters, or 1.5 others, per token."""
    ascii_chars = sum(ord(ch) < 128 for ch in text)
    return round(ascii_chars / 4 + (len(text) - ascii_chars) / 1.5)


def is_private(name: str) -> bool:
    return not name.endswith(PUBLIC_PROFILE) and bool(PRIVATE.search(name))


def runtime_files() -> dict[str, str]:
    """The portable core, as {relative path: text}. Private files are never included."""
    return {
        str(p.relative_to(SKILL)): p.read_text(encoding="utf-8")
        for p in sorted(SKILL.rglob("*"))
        if p.is_file() and not p.name.startswith(".") and not is_private(str(p.relative_to(SKILL)))
    }
