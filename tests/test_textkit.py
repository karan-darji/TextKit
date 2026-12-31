"""Static and tooling tests. None of these call a model or measure writing quality."""
import json
import re
import tomllib
import zipfile

import pytest
import yaml

import build
import common
import context_budget
import run_evals
import validate

CFG = common.config()
NAMES = [c["name"] for c in CFG["commands"]]


@pytest.fixture(scope="session")
def dist(tmp_path_factory):
    build.DIST = tmp_path_factory.mktemp("dist")
    build.build()
    return build.DIST


def entries(path):
    with zipfile.ZipFile(path) as z:
        assert z.testzip() is None
        return {n: z.read(n).decode() for n in z.namelist() if not n.endswith(".png")}


# --- registry and core ---

def test_repository_passes_static_validation():
    assert validate.check() == []


def test_exactly_twenty_unique_commands():
    assert len(NAMES) == len(set(NAMES)) == 20


def test_seven_modules_each_used():
    assert len(CFG["modules"]) == 7 == len({c["module"] for c in CFG["commands"]})


def test_routing_table_lists_each_command_once():
    listed = [n for row in common.routing_table(CFG).splitlines()[2:] for n in row.split("|")[1].strip().split(", ")]
    assert sorted(listed) == sorted(NAMES)


def test_generated_files_are_current():
    assert [str(p) for p, text in build.generated(CFG).items() if not p.exists() or p.read_text(encoding="utf-8") != text] == []


def test_skill_frontmatter_uses_only_portable_fields():
    meta, _ = common.split_frontmatter((common.SKILL / "SKILL.md").read_text())
    assert set(meta) <= {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}


def test_versions_match():
    project = tomllib.loads((common.ROOT / "pyproject.toml").read_text())["project"]
    assert project["version"] == CFG["version"]
    assert f"## {CFG['version']}" in (common.ROOT / "CHANGELOG.md").read_text()


def test_logo_is_packaged(dist):
    claude = entries(dist / "textkit-claude-plugin.zip")
    icon = json.loads(claude[".claude-plugin/plugin.json"])["icon"].removeprefix("./")
    assert claude[icon].startswith("<svg") and (common.ROOT / icon).is_file()
    with zipfile.ZipFile(dist / "textkit-codex.zip") as z:
        interface = json.loads(z.read("plugins/textkit/plugin.json"))["extensions"]["com.openai"]["interface"]
        assert z.read("plugins/textkit/" + interface["logo"].removeprefix("./")).startswith(b"\x89PNG")
    assert (common.ROOT / interface["logo"]).is_file()


# --- selective loading and budget ---

def test_no_command_loads_unrelated_files():
    always = {f for c in CFG["commands"] for f in common.files_for(c)}
    assert not always & {"references/strict.md", "references/humanizer-examples.md", "references/file-editing.md",
                         "agents/validator.md", "agents/writer.md", "assets/profile.example.yaml"}
    assert {c["name"] for c in CFG["commands"] if len(common.files_for(c)) > 1} == {"humanize", "gu-en", "en-gu"}


def test_context_budget():
    report = context_budget.report()
    assert report["over_limit"] == []
    assert set(report["operations"]) == set(NAMES)
    assert max(report["operations"].values()) < report["whole_core"] / 3


# --- validation policy ---

def test_strict_policy_is_bounded():
    assert CFG["validation_policy"] == {"max_corrections": 1, "max_model_calls": 4, "max_validator_calls": 2}
    strict = common.runtime_files()["references/strict.md"]
    assert "One correction, two validator runs and four model calls are the maximum" in strict
    assert "Never describe self-review as independent" in strict


def test_validator_example_matches_schema():
    text = common.runtime_files()["agents/validator.md"]
    data = json.loads(re.search(r"```json\n(.*?)```", text, re.S).group(1))
    assert set(data) == {"status", "validation_type", "issues", "revision_required"}
    codes = set(re.findall(r"^\| ([A-Z_]+) \|", text, re.M))
    assert data["issues"][0]["code"] in codes and len(codes) >= 12
    for status in ("needs_review", "unavailable"):
        assert status in text


def test_native_validators_cannot_delegate(dist):
    meta, _ = common.split_frontmatter(entries(dist / "textkit-claude-plugin.zip")["agents/textkit-validator.md"])
    assert meta["tools"] == "Read"
    meta, _ = common.split_frontmatter(entries(dist / "textkit-gemini.zip")["agents/textkit-validator.md"])
    assert meta["tools"] == ["read_file"]
    meta, _ = common.split_frontmatter(entries(dist / "textkit-opencode.zip")[".opencode/agents/textkit-validator.md"])
    assert {p["action"] for p in meta["permissions"] if p["effect"] == "deny"} == {"edit", "shell", "subagent"}


# --- packages ---

def test_every_target_builds(dist):
    report = json.loads((dist / "build-report.json").read_text())
    assert {a["file"] for a in report["artifacts"]} == {p.name for p in dist.iterdir()} - {"build-report.json"}
    assert len(report["artifacts"]) == 10


def test_packages_are_clean_and_complete(dist):
    for path in dist.glob("*.zip"):
        files = entries(path)
        assert not [n for n in files if build.FORBIDDEN.search(n) or common.is_private(n)], path.name
        prefix = next(n for n in files if n.endswith("textkit/SKILL.md")).removesuffix("SKILL.md")
        assert {n.removeprefix(prefix) for n in files if n.startswith(prefix)} >= set(common.runtime_files())
        assert f"{prefix}LICENSE.txt" in files and f"{prefix}THIRD_PARTY_NOTICES.md" in files


def test_manifests_and_wrappers_parse(dist):
    for path in dist.glob("*.zip"):
        for name, text in entries(path).items():
            if name.endswith(".json"):
                json.loads(text)
            elif name.endswith(".toml"):
                assert tomllib.loads(text)
            elif name.endswith(".yaml"):
                assert yaml.safe_load(text)


def test_wrappers_match_commands(dist):
    for package, suffix, extra in (("claude-plugin", ".md", set()), ("claude-standalone", ".md", set()), ("gemini", ".toml", {"textkit"})):
        files = entries(dist / f"textkit-{package}.zip")
        found = {n.split("/")[1].removesuffix(suffix) for n in files if n.startswith("commands/")}
        assert found == set(NAMES) | extra


def test_claude_commands_load_in_chat_when_typed(dist):
    # Claude chat loads a command as a skill, so the model must be allowed to open it.
    for package in ("claude-plugin", "claude-standalone"):
        files = entries(dist / f"textkit-{package}.zip")
        for name in NAMES:
            meta, body = common.split_frontmatter(files[f"commands/{name}.md"])
            assert "disable-model-invocation" not in meta
            assert f"only when the user types /{name} or /textkit:{name}." in meta["description"]
            assert "`textkit` skill" in body and f"`{name}` operation" in body


def test_every_entry_point_accepts_typed_commands(dist):
    skill = entries(dist / "textkit-skill.zip")["textkit/SKILL.md"]
    assert all(form in skill for form in ("`/short`", "`/textkit:short`", "`$textkit short`", "`textkit: gu-en`"))
    for name in ("universal", "chatgpt-instructions", "gemini-instructions"):
        assert "`/textkit:" in (dist / f"textkit-{name}.md").read_text(encoding="utf-8")


def test_claude_wrappers_point_to_real_files(dist):
    files = entries(dist / "textkit-claude-plugin.zip")
    for c in CFG["commands"]:
        meta, body = common.split_frontmatter(files[f"commands/{c['name']}.md"])
        paths = re.findall(r"\$\{CLAUDE_PLUGIN_ROOT\}/([^`]+)", body)
        assert paths and all(p in files for p in paths)


def test_user_text_is_never_spliced_into_templates(dist):
    for path in dist.glob("*.zip"):
        for name, text in entries(path).items():
            if name.startswith("commands/"):
                assert "{{args}}" not in text and "$ARGUMENTS" not in text and "!{" not in text and "!`" not in text


def test_standalone_prompts(dist):
    assert len((dist / "textkit-chatgpt-instructions.md").read_text()) <= build.CHATGPT_LIMIT
    text = (dist / "textkit-universal.md").read_text()
    assert not re.search(r"(modules|references|agents)/", text)
    assert all(f"`{n}`" in text for n in NAMES) and all(f"**H{i:02}**" in text for i in range(1, 61))


def test_builds_are_reproducible(dist):
    first = (dist / "textkit-skill.zip").read_bytes()
    build.build("skill")
    assert (dist / "textkit-skill.zip").read_bytes() == first


@pytest.mark.parametrize("name,private", [
    ("profiles/me.yaml", True), ("my-profile.yaml", True), ("references/profile.yml", True), (".env", True),
    ("assets/profile.example.yaml", False), ("textkit/assets/profile.example.yaml", False), ("modules/tone.md", False)])
def test_private_profiles_are_recognised(name, private):
    assert common.is_private(name) is private


def test_private_file_blocks_a_package():
    with pytest.raises(SystemExit):
        build.verify("x.zip", {"textkit/SKILL.md": "x", "textkit/LICENSE.txt": "x", "textkit/my-profile.yaml": "x"})


# --- installing straight from the repository ---

def test_repository_is_an_installable_plugin():
    files = build.repo_plugin(CFG)
    version = {n: json.loads(t)["version"] for n, t in files.items() if n.endswith(("plugin.json", "extension.json"))}
    assert set(version) == {"plugin.json", ".claude-plugin/plugin.json", ".codex-plugin/plugin.json",
                            ".cursor-plugin/plugin.json", "gemini-extension.json"}
    assert set(version.values()) == {CFG["version"]}
    for name in version:
        manifest = json.loads(files[name])
        for key in ("skills", "agents"):
            assert key not in manifest or (common.ROOT / manifest[key]).exists(), f"{name}: {key}"
    on_disk = {p.name for p in (common.ROOT / "commands").iterdir()}
    assert on_disk == {f"{n}.md" for n in NAMES} | {f"{n}.toml" for n in [*NAMES, "textkit"]}
    assert not (common.ROOT / "agents").exists()  # Claude Code and Gemini CLI would both read it


# --- documentation and evaluation fixtures ---

def test_three_documented_examples_per_command():
    text = (common.ROOT / "docs/commands.md").read_text()
    for name in NAMES:
        section = re.search(rf"^### /{re.escape(name)}\n(.*?)(?=^##|\Z)", text, re.S | re.M)
        assert section and section.group(1).count("→") >= 3, name


def test_unchanged_and_injection_cases_exist():
    tags = [t for c in common.cases() for t in c.get("tags", [])]
    assert tags.count("unchanged") >= 8 and tags.count("injection") >= 2 and tags.count("acceptance") == 25


def test_literal_scoring():
    case = {"must_include": ["Friday", "two|2"], "must_exclude": ["will deploy"]}
    assert run_evals.literal_failures(case, "We might deploy on friday with 2 people") == []
    assert len(run_evals.literal_failures(case, "We will deploy")) == 3
    assert run_evals.literal_failures({"must_exclude": ["yo"]}, "Could you fix it?") == []


def test_trace_reader_and_retry_limit():
    use = lambda name, **kw: json.dumps({"message": {"content": [{"type": "tool_use", "name": name, "input": kw}]}})
    trace = run_evals.read_trace([use("Read", file_path="/x/skills/textkit/modules/rewrite.md"), use("Read", file_path="/etc/hosts"),
                                  use("Agent"), use("Agent"), use("Agent"), "noise",
                                  json.dumps({"type": "result", "result": "Done", "total_cost_usd": 0.01})])
    assert trace == {"output": "Done", "files": ["modules/rewrite.md"], "validator_calls": 3, "cost_usd": 0.01}
    assert "limit 2" in run_evals.score({"tags": ["strict"]}, trace)[0]
    assert "without a strict request" in run_evals.score({}, {"output": "x", "validator_calls": 1})[0]
