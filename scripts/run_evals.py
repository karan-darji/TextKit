"""Run or score TextKit's evaluation cases against a real model.

  python scripts/run_evals.py list [--tag acceptance]
  python scripts/run_evals.py run --tag acceptance     uses the `claude` CLI and your account
  python scripts/run_evals.py score results.jsonl      re-score saved outputs

Only literal checks (must_include, must_exclude) are automatic. `expected`, `preserve` and
`forbidden` need a human or model judge, so a clean score is not proof of quality.
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

from common import DIST, ROOT, cases, config

MAX_VALIDATORS = config()["validation_policy"]["max_validator_calls"]


def select(tag=None, command=None, ids=None) -> list[dict]:
    return [c for c in cases() if (not tag or tag in c.get("tags", []))
            and (not command or c["command"] == command) and (not ids or c["id"] in ids)]


def has_phrase(text: str, phrase: str) -> bool:
    """Match whole words, so that 'yo' is not found in 'you'."""
    start = r"\b" if phrase[0].isalnum() else ""
    end = r"\b" if phrase[-1].isalnum() else ""
    return bool(re.search(start + re.escape(phrase) + end, text))


def literal_failures(case: dict, output: str) -> list[str]:
    text = output.lower()
    bad = [f"missing {want!r}" for want in case.get("must_include", [])
           if not any(alt.strip().lower() in text for alt in want.split("|"))]
    return bad + [f"contains {no!r}" for no in case.get("must_exclude", []) if has_phrase(text, no.lower())]


def prompt(case: dict) -> str:
    return "\n\n".join(filter(None, [f"/textkit:{case['command']} {case.get('instruction', '')}".strip(), case["input"]]))


def read_trace(lines) -> dict:
    """Pull the answer, the TextKit files read and the validator runs out of stream-json output."""
    out = {"output": "", "files": [], "validator_calls": 0, "cost_usd": None}
    for line in lines:
        try:
            event = json.loads(line)
        except ValueError:
            continue
        for block in (event.get("message") or {}).get("content") or []:
            if not isinstance(block, dict) or block.get("type") != "tool_use":
                continue
            args = block.get("input") or {}
            if block["name"] == "Read" and "/skills/textkit/" in args.get("file_path", ""):
                out["files"].append(args["file_path"].split("/skills/textkit/")[1])
            if block["name"] in ("Agent", "Task") and not event.get("parent_tool_use_id"):
                out["validator_calls"] += 1
        if event.get("type") == "result":
            out |= {"output": event.get("result") or "", "cost_usd": event.get("total_cost_usd")}
            if event.get("is_error"):
                out["error"] = out["output"]
    return out


def score(case: dict, result: dict) -> list[str]:
    bad = [f"run failed: {result['error']}"] if result.get("error") else literal_failures(case, result["output"])
    if result.get("validator_calls", 0) > MAX_VALIDATORS:
        bad.append(f"{result['validator_calls']} validator runs, limit {MAX_VALIDATORS}")
    if result.get("validator_calls") and "strict" not in case.get("tags", []):
        bad.append("validator started without a strict request")
    return bad


def run(chosen: list[dict], cli: str, model: str, out: Path) -> list[dict]:
    results = []
    with tempfile.TemporaryDirectory() as tmp:
        plugin = Path(tmp) / "textkit"
        with zipfile.ZipFile(DIST / "textkit-claude-plugin.zip") as z:
            z.extractall(plugin)
        for case in chosen:
            cmd = [cli, "-p", prompt(case), "--plugin-dir", str(plugin), "--add-dir", str(plugin), "--model", model,
                   "--tools", "Read,Agent,Skill", "--allowedTools", "Read,Agent,Skill", "--setting-sources", "",
                   "--strict-mcp-config", "--no-session-persistence", "--output-format", "stream-json", "--verbose"]
            done = subprocess.run(cmd, cwd=tmp, capture_output=True, text=True, timeout=300)
            results.append({"id": case["id"], "model": model, **read_trace(done.stdout.splitlines())})
            with out.open("a", encoding="utf-8") as f:
                f.write(json.dumps(results[-1], ensure_ascii=False) + "\n")
            if "authenticate" in results[-1].get("error", ""):
                sys.exit(f"Stopped: {results[-1]['error']}")
    return results


def summarize(results: list[dict]) -> int:
    by_id, failed = {c["id"]: c for c in cases()}, 0
    for r in results:
        bad = score(by_id[r["id"]], r)
        failed += bool(bad)
        print(f"{'FAIL' if bad else 'ok  '} {r['id']}" + "".join(f"\n       {b}" for b in bad))
    print(f"\n{len(results) - failed}/{len(results)} passed the literal checks. Meaning and style still need a judge.")
    return failed


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("action", choices=["list", "run", "score"])
    p.add_argument("results", nargs="?", type=Path)
    p.add_argument("--tag"), p.add_argument("--command"), p.add_argument("--id", action="append")
    p.add_argument("--cli", default="claude"), p.add_argument("--model", default="sonnet")
    a = p.parse_args()
    if a.action == "score":
        if not a.results:
            p.error("score needs a results file")
        return bool(summarize([json.loads(l) for l in a.results.read_text(encoding="utf-8").splitlines() if l.strip()]))
    chosen = select(a.tag, a.command, a.id)
    if a.action == "list":
        for c in chosen:
            print(f"{c['id']:20}{' '.join(c['input'].split())[:90]}")
        print(f"{len(chosen)} cases")
        return 0
    out = a.results or ROOT / "evals" / "results" / f"{a.model}.jsonl"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.unlink(missing_ok=True)
    return bool(summarize(run(chosen, a.cli, a.model, out)))


if __name__ == "__main__":
    sys.exit(main())
