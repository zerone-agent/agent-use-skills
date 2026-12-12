# InsightFlow Platform Support Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended)
> or superpowers:executing-plans to implement this plan task-by-task.
> Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Add bilingual InsightFlow installation support for the eight current Agent-Ready skills and expose it
through skill introductions and both README framework lists.

**Architecture:** Treat each existing Zerone guide as the source of truth and create a parallel
`awesome-skills/insightflow/` documentation tree. Apply a deterministic platform-name transformation while preserving
product names, upstream repositories, packages, commands, and `~/.agents/skills/` paths. The two reviewed CLI-based
guides use an explicit Universal-target and symlink workflow instead. Add navigation links only after their targets
exist, then run repository-wide scope and content checks.

**Tech Stack:** Markdown, Python 3 standard library for read-only validation, Git.

## Global Constraints

- First batch is exactly `skill-market`, `zhub-management`, `jev-router`, `obsidian-cli`, `officecli`, `opencli`,
  `ego-browser`, and `feishu-cli`.
- Create exactly 16 installation guides under `awesome-skills/insightflow/`.
- Use `~/.agents/skills/<skill-name>/` and the same symlink-based installation commands as each Zerone source guide,
  except for the reviewed `ego-browser` and `feishu-cli` CLI workflows described below.
- Replace platform references to Zerone with InsightFlow, but preserve the product name `Zerone Hub Management`
  and upstream `Zerone-Agent` GitHub organization.
- Do not invent an InsightFlow website: replace `[Zerone](https://www.zerone.run/)` prerequisites with plain
  `InsightFlow` text.
- Do not modify skill bodies, `agent-ready/`, other platform guides, or non-first-batch introductions.
- Keep bilingual file structures parallel and put the InsightFlow link immediately after the existing Zerone link.
- Add `InsightFlow` immediately after `Zerone` in both README framework lists.

## Review Follow-up

- The original exact-transformation rule is superseded for `ego-browser` and `feishu-cli`. Those guides use
  `npx skills add ... --agent universal -y -g` and explicit symlinks from `~/.config/agents/skills/` to
  `~/.agents/skills/`; the Feishu guide also reruns its link loop after updates.
- Standard-guide acceptance applies the approved Chinese translations and an explicit allowlist of line wraps.
  It strips trailing horizontal whitespace only and preserves newlines, leading indentation, lists, and paragraphs.
  Fenced Bash blocks must match the expected transformed sources byte-for-byte. The `skill-market` verification
  command is the one approved exception: it invokes `market.py` through `python3` because the repository file mode is
  `100644`.
- CLI-guide acceptance additionally checks `bash -n` syntax, source product name preservation, explicit Universal
  symlink direction, Feishu update re-link instructions, uninstall cleanup, idempotent linking, and the empty-source
  no-match path. Install and uninstall blocks are selected by section heading and unique command markers rather than
  array indexes.
- The final branch-level script executes the Task 1 guide contract embedded in this plan instead of duplicating CLI
  assertions. This keeps one authoritative guide/CLI acceptance path while retaining an independent navigation gate.
- The implementation plan retains repeated transformation code because the validation step independently recomputes
  the expected output; sharing the implementation under test would weaken that check.
- Existing commits are not rewritten solely to normalize commit-message scopes. New commits use scoped subjects.
- Branch scope includes `.gitignore` for the isolated worktree and removal of Feishu's stale seven-platform
  verification claim in both introduction files.

---

### Task 1: Create the InsightFlow Installation Guides

**Files:**
- Create: `awesome-skills/insightflow/skill-market/INSTALL-en.md` and `INSTALL-zh.md`
- Create: `awesome-skills/insightflow/zhub-management/INSTALL-en.md` and `INSTALL-zh.md`
- Create: `awesome-skills/insightflow/jev-router/INSTALL-en.md` and `INSTALL-zh.md`
- Create: `awesome-skills/insightflow/obsidian-cli/INSTALL-en.md` and `INSTALL-zh.md`
- Create: `awesome-skills/insightflow/officecli/INSTALL-en.md` and `INSTALL-zh.md`
- Create: `awesome-skills/insightflow/opencli/INSTALL-en.md` and `INSTALL-zh.md`
- Create: `awesome-skills/insightflow/ego-browser/INSTALL-en.md` and `INSTALL-zh.md`
- Create: `awesome-skills/insightflow/feishu-cli/INSTALL-en.md` and `INSTALL-zh.md`
- Consume: the corresponding 16 files under `awesome-skills/zerone/<skill-name>/`

**Interfaces:**
- Consumes: existing Zerone Markdown guides as read-only sources.
- Produces: `awesome-skills/insightflow/{skill-name}/INSTALL-{lang}.md`, where `skill-name` is one of the eight names
  above and `lang` is `en` or `zh`.

- [ ] **Step 1: Run the missing-guide preflight and verify it fails**

Run:

```bash
python3 - <<'PY'
from pathlib import Path

skills = ("skill-market", "zhub-management", "jev-router", "obsidian-cli", "officecli", "opencli", "ego-browser", "feishu-cli")
missing = [path for skill in skills for lang in ("en", "zh") if not (path := Path(f"awesome-skills/insightflow/{skill}/INSTALL-{lang}.md")).is_file()]
assert not missing, "Missing guides:\n" + "\n".join(map(str, missing))
PY
```

Expected: FAIL with an assertion listing all 16 missing guides.

- [ ] **Step 2: Create all 16 guides using the base transformation and reviewed exceptions**

For each source/target pair, read the source and apply this base transformation. Then apply the approved Chinese
translations and line wrapping described in the acceptance checks below. For `ego-browser` and `feishu-cli`, use the
Universal-target and explicit-symlink commands instead of preserving the original CLI installer commands.
Use file-writing tools for the new Markdown files; do not alter the sources.

```python
def transform(source: str) -> str:
    product_token = "@@INSIGHTFLOW_PRESERVE_PRODUCT@@"
    upstream_token = "@@INSIGHTFLOW_PRESERVE_UPSTREAM@@"
    text = source.replace("[Zerone](https://www.zerone.run/)", "InsightFlow")
    text = text.replace("Zerone Hub Management", product_token)
    text = text.replace("https://github.com/Zerone-Agent/", upstream_token)
    text = text.replace("Zerone", "InsightFlow")
    return text.replace(product_token, "Zerone Hub Management").replace(upstream_token, "https://github.com/Zerone-Agent/")
```

This produces, for example, `# Installing Zerone Hub Management for InsightFlow`, while retaining `@zerone-agent/zhub`,
`https://github.com/zerone-agents/agent-hub`, and `https://github.com/Zerone-Agent/agent-use-skills` unchanged.
The 12 standard guides retain their source Bash blocks byte-for-byte, except that `skill-market` invokes
`market.py` through `python3` to avoid the repository's non-executable `100644` mode. The two reviewed CLI-based guides
intentionally replace their installer commands with `--agent universal` and explicit symlink steps.

- [ ] **Step 3: Verify guide count, transformation, commands, and preserved names**

Run:

```bash
python3 - <<'PY'
from pathlib import Path
import os
import re
import subprocess
import tempfile

skills = ("skill-market", "zhub-management", "jev-router", "obsidian-cli", "officecli", "opencli", "ego-browser", "feishu-cli")

def transform(source: str) -> str:
    product_token = "@@INSIGHTFLOW_PRESERVE_PRODUCT@@"
    upstream_token = "@@INSIGHTFLOW_PRESERVE_UPSTREAM@@"
    text = source.replace("[Zerone](https://www.zerone.run/)", "InsightFlow")
    text = text.replace("Zerone Hub Management", product_token)
    text = text.replace("https://github.com/Zerone-Agent/", upstream_token)
    text = text.replace("Zerone", "InsightFlow")
    return text.replace(product_token, "Zerone Hub Management").replace(upstream_token, "https://github.com/Zerone-Agent/")

def bash_blocks(text: str) -> list[str]:
    return re.findall(r"```bash\n(.*?)```", text, re.DOTALL)

INSTALL_HEADINGS = ("## Installation Steps", "## 安装步骤")
UNINSTALL_HEADINGS = ("## Uninstallation", "## 卸载")

def bash_blocks_in_section(text: str, headings: tuple[str, ...]) -> list[str]:
    for heading in headings:
        match = re.search(rf"(?m)^{re.escape(heading)}\n(.*?)(?=^## |\Z)", text, re.DOTALL)
        if match:
            return re.findall(r"```bash\n(.*?)```", match.group(1), re.DOTALL)
    raise AssertionError(f"Missing section headings: {headings}")

def unique_block_containing(blocks: list[str], markers: tuple[str, ...]) -> str:
    candidates = [block for block in blocks if all(marker in block for marker in markers)]
    assert len(candidates) == 1, f"Expected one block containing {markers}, found {len(candidates)}"
    return candidates[0]

translations = {
    ("jev-router", "zh"): ('- "do you have jev-router?"', '- "你是否有 jev-router 技能？"'),
    ("obsidian-cli", "zh"): ('- "Read my daily note"\n- "Search my vault for meeting notes"\n- "do you have obsidian-cli?"', '- "读取我的每日笔记"\n- "在我的笔记库中搜索会议笔记"\n- "你是否有 obsidian-cli 技能？"'),
    ("officecli", "zh"): ('- "do you have officecli?"', '- "你是否有 officecli 技能？"'),
    ("opencli", "zh"): ('- "do you have opencli-browser?"\n- "do you have opencli-explorer?"', '- "你是否有 opencli-browser 技能？"\n- "你是否有 opencli-explorer 技能？"'),
    ("skill-market", "zh"): ('- "do you have skill-market?"', '- "你是否有 skill-market 技能？"'),
    ("zhub-management", "zh"): ('- "do you have zhub-management?"', '- "你是否有 zhub-management 技能？"'),
}

wrap_replacements = {
    ("jev-router", "en"): (
        '- Docker with Docker Compose installed (only needed when deploying a new Router instance; managing an existing one is not affected)',
        '- Docker with Docker Compose installed (only needed when deploying a new Router instance;\n  managing an existing one is not affected)',
    ),
    ("officecli", "en"): (
        'This installs all 11 skills: `officecli`, `officecli-docx`, `officecli-pptx`, `officecli-xlsx`, `officecli-academic-paper`, `officecli-pitch-deck`, `officecli-data-dashboard`, `officecli-financial-model`, `officecli-word-form`, `morph-ppt`, `morph-ppt-3d`.',
        'This installs all 11 skills: `officecli`, `officecli-docx`, `officecli-pptx`, `officecli-xlsx`,\n`officecli-academic-paper`, `officecli-pitch-deck`, `officecli-data-dashboard`, `officecli-financial-model`,\n`officecli-word-form`, `morph-ppt`, `morph-ppt-3d`.',
    ),
    ("officecli", "zh"): (
        '这将安装全部 11 个技能：`officecli`、`officecli-docx`、`officecli-pptx`、`officecli-xlsx`、`officecli-academic-paper`、`officecli-pitch-deck`、`officecli-data-dashboard`、`officecli-financial-model`、`officecli-word-form`、`morph-ppt`、`morph-ppt-3d`。',
        '这将安装全部 11 个技能：`officecli`、`officecli-docx`、`officecli-pptx`、`officecli-xlsx`、\n`officecli-academic-paper`、`officecli-pitch-deck`、`officecli-data-dashboard`、`officecli-financial-model`、\n`officecli-word-form`、`morph-ppt`、`morph-ppt-3d`。',
    ),
    ("opencli", "en"): (
        '1. Download the latest `opencli-extension-v{version}.zip` from the [Releases page](https://github.com/jackwener/OpenCLI/releases)',
        '1. Download the latest `opencli-extension-v{version}.zip` from the\n   [Releases page](https://github.com/jackwener/OpenCLI/releases)',
    ),
}

market_command = "~/.agents/agent-use-skills/awesome-skills/skills/skill-market/scripts/market.py list"
command_replacements = {
    ("skill-market", "en"): (market_command, f"python3 {market_command}"),
    ("skill-market", "zh"): (market_command, f"python3 {market_command}"),
}

def normalize(text: str) -> str:
    return "\n".join(line.rstrip() for line in text.splitlines())

assert normalize("- item\n\nParagraph") != normalize("- item Paragraph")
assert normalize("Paragraph\n\n    code") != normalize("Paragraph\n\n  code")
assert normalize("\nParagraph\n") != normalize("Paragraph")
assert normalize("  Paragraph") != normalize("Paragraph")

def verify_guide_text(lang: str, output: str, guide_path: Path) -> None:
    in_code = False
    for line in output.splitlines():
        if line.startswith("```"):
            in_code = not in_code
            continue
        if in_code:
            continue
        assert len(line) <= 120, f"Non-code line exceeds 120 characters: {guide_path}"
        if lang == "zh":
            quoted = re.match(r'^\s*-\s+"([^"]+)"\s*$', line)
            if quoted:
                assert any("\u4e00" <= char <= "\u9fff" for char in quoted.group(1)), guide_path
            assert not any(phrase in line for phrase in ("do you have", "Read my daily note", "Search my vault")), guide_path
        else:
            assert not any("\u4e00" <= char <= "\u9fff" for char in line), guide_path

def verify_cli_guide(skill: str, lang: str, output: str, guide_path: Path) -> None:
    verify_guide_text(lang, output, guide_path)
    assert "--agent universal" in output, f"Missing Universal target: {guide_path}"
    assert "~/.config/agents/skills/" in output or '"$HOME"/.config/agents/skills/' in output, guide_path
    assert "including InsightFlow" not in output and "包括 InsightFlow" not in output, guide_path
    assert "~/.agents" in output, f"Missing agents path: {guide_path}"
    if skill == "ego-browser":
        assert "ego-browser" in output and "ego lite" in output, guide_path
        install_block = unique_block_containing(
            bash_blocks_in_section(output, INSTALL_HEADINGS),
            ("--agent universal", "ln -s ~/.config/agents/skills/ego-browser ~/.agents/skills/ego-browser"),
        )
        uninstall = unique_block_containing(
            bash_blocks_in_section(output, UNINSTALL_HEADINGS),
            ("rm -f ~/.agents/skills/ego-browser", "rm -rf ~/.config/agents/skills/ego-browser"),
        )
        assert "ln -s ~/.config/agents/skills/ego-browser ~/.agents/skills/ego-browser" in install_block, guide_path
        assert "rm -f ~/.agents/skills/ego-browser" in uninstall, guide_path
        assert "rm -rf ~/.config/agents/skills/ego-browser" in uninstall, guide_path
        with tempfile.TemporaryDirectory() as home:
            source = Path(home) / ".config/agents/skills/ego-browser"
            source.mkdir(parents=True)
            target = Path(home) / ".agents/skills"
            target.mkdir(parents=True)
            (target / "ego-browser").symlink_to(source, target_is_directory=True)
            (target / "unrelated").mkdir()
            (source.parent / "unrelated").mkdir()
            cleanup = "\n".join(line for line in uninstall.splitlines() if line.startswith("rm "))
            subprocess.run(["bash", "-c", cleanup], env=dict(os.environ, HOME=home), check=True)
            assert not (target / "ego-browser").is_symlink() and not (target / "ego-browser").exists(), guide_path
            assert not source.exists(), guide_path
            assert (target / "unrelated").is_dir(), guide_path
            assert (source.parent / "unrelated").is_dir(), guide_path
        return
    assert "Feishu CLI" in output and "lark-cli" in output and "@larksuite/cli" in output, guide_path
    install_block = unique_block_containing(
        bash_blocks_in_section(output, INSTALL_HEADINGS),
        ("npx skills add larksuite/cli", "--agent universal", "for skill in"),
    )
    assert 'ln -s "$skill" "$HOME/.agents/skills/$name"' in install_block, guide_path
    assert "Re-run the symlink loop in step 2" in output or "重新执行第 2 步中的符号链接循环" in output, guide_path
    uninstall = unique_block_containing(
        bash_blocks_in_section(output, UNINSTALL_HEADINGS),
        ("rm -rf ~/.agents/skills/lark-*", "rm -rf ~/.config/agents/skills/lark-*"),
    )
    assert "rm -rf ~/.agents/skills/lark-*" in uninstall, guide_path
    assert "rm -rf ~/.config/agents/skills/lark-*" in uninstall, guide_path
    loop_setup = "mkdir -p ~/.agents/skills\n" + install_block[install_block.index("for skill"):]
    with tempfile.TemporaryDirectory() as home:
        source = Path(home) / ".config/agents/skills"
        for name in ("lark-one", "lark-two", "unrelated"):
            (source / name).mkdir(parents=True, exist_ok=True)
        target = Path(home) / ".agents/skills"
        target.mkdir(parents=True)
        (target / "lark-one").symlink_to(target / "lark-one")
        (target / "unrelated").mkdir()
        env = dict(os.environ, HOME=home)
        subprocess.run(["bash", "-c", loop_setup], env=env, check=True)
        subprocess.run(["bash", "-c", loop_setup], env=env, check=True)
        assert (target / "lark-one").resolve() == (source / "lark-one").resolve(), guide_path
        assert (target / "lark-two").resolve() == (source / "lark-two").resolve(), guide_path
        assert (target / "unrelated").is_dir(), guide_path
        cleanup = "\n".join(line for line in uninstall.splitlines() if line.startswith("rm "))
        subprocess.run(["bash", "-c", cleanup], env=env, check=True)
        assert not (target / "lark-one").is_symlink() and not (target / "lark-one").exists(), guide_path
        assert not (target / "lark-two").is_symlink() and not (target / "lark-two").exists(), guide_path
        assert not (source / "lark-one").exists() and not (source / "lark-two").exists(), guide_path
        assert (target / "unrelated").is_dir() and (source / "unrelated").is_dir(), guide_path
    with tempfile.TemporaryDirectory() as home:
        (Path(home) / ".config/agents/skills").mkdir(parents=True)
        subprocess.run(["bash", "-c", loop_setup], env=dict(os.environ, HOME=home), check=True)
        assert not list((Path(home) / ".agents/skills").glob("lark-*")), guide_path

targets = []
for skill in skills:
    for lang in ("en", "zh"):
        source = Path(f"awesome-skills/zerone/{skill}/INSTALL-{lang}.md").read_text()
        target = Path(f"awesome-skills/insightflow/{skill}/INSTALL-{lang}.md")
        output = target.read_text()
        targets.append(target)
        for block in bash_blocks(output):
            subprocess.run(["bash", "-n"], input=block, text=True, check=True)
        if skill in ("ego-browser", "feishu-cli"):
            verify_cli_guide(skill, lang, output, target)
            continue
        expected = transform(source)
        if (skill, lang) in translations:
            old, new = translations[(skill, lang)]
            assert old in expected, f"Missing approved translation source: {target}"
            expected = expected.replace(old, new)
        if (skill, lang) in wrap_replacements:
            old, new = wrap_replacements[(skill, lang)]
            assert old in expected, f"Missing approved wrap source: {target}"
            expected = expected.replace(old, new)
        if (skill, lang) in command_replacements:
            old, new = command_replacements[(skill, lang)]
            assert old in expected, f"Missing approved command source: {target}"
            expected = expected.replace(old, new)
        assert normalize(output) == normalize(expected), f"Unexpected transformation: {target}"
        assert bash_blocks(output) == bash_blocks(expected), f"Changed bash commands: {target}"
        assert "www.zerone.run" not in output, f"Wrong prerequisite URL: {target}"
        scrubbed = output.replace("Zerone Hub Management", "").replace("https://github.com/Zerone-Agent/", "")
        assert "Zerone" not in scrubbed, f"Unconverted platform name: {target}"
        assert "~/.agents" in output, f"Missing agents path: {target}"
assert len(targets) == 16
print("PASS: 16 InsightFlow guides satisfy standard and reviewed CLI rules")
PY
```

Expected: `PASS: 16 InsightFlow guides satisfy standard and reviewed CLI rules`.

- [ ] **Step 4: Review and commit only the new guides**

Stage the new guides, then run `git diff --cached --check` and `git diff --cached --stat`. Expected: no whitespace
errors and exactly 16 new files under `awesome-skills/insightflow/`.

```bash
git add awesome-skills/insightflow
git diff --cached --check
git diff --cached --stat
git commit -m "docs(insightflow): add Agent-Ready installation guides"
```

### Task 2: Add InsightFlow Links to First-Batch Skill Introductions

**Files:**
- Modify: `awesome-skills/introductions/en/skill-market.md` and `awesome-skills/introductions/zh/skill-market.md`
- Modify: `awesome-skills/introductions/en/zhub-management.md` and `awesome-skills/introductions/zh/zhub-management.md`
- Modify: `awesome-skills/introductions/en/jev-router.md` and `awesome-skills/introductions/zh/jev-router.md`
- Modify: `awesome-skills/introductions/en/obsidian-cli.md` and `awesome-skills/introductions/zh/obsidian-cli.md`
- Modify: `awesome-skills/introductions/en/officecli.md` and `awesome-skills/introductions/zh/officecli.md`
- Modify: `awesome-skills/introductions/en/opencli.md` and `awesome-skills/introductions/zh/opencli.md`
- Modify: `awesome-skills/introductions/en/ego-browser.md` and `awesome-skills/introductions/zh/ego-browser.md`
- Modify: `awesome-skills/introductions/en/feishu-cli.md` and `awesome-skills/introductions/zh/feishu-cli.md`

**Interfaces:**
- Consumes: the 16 installation guides produced by Task 1.
- Produces: one clickable `- [InsightFlow](../../insightflow/<skill-name>/INSTALL-<lang>.md)` line
  immediately after each existing Zerone line.

- [ ] **Step 1: Run the missing-link preflight and verify it fails**

Run:

```bash
python3 - <<'PY'
from pathlib import Path

skills = ("skill-market", "zhub-management", "jev-router", "obsidian-cli", "officecli", "opencli", "ego-browser", "feishu-cli")
missing = []
for skill in skills:
    for lang in ("en", "zh"):
        path = Path(f"awesome-skills/introductions/{lang}/{skill}.md")
        link = f"- [InsightFlow](../../insightflow/{skill}/INSTALL-{lang}.md)"
        if link not in path.read_text():
            missing.append(f"{path}: {link}")
assert not missing, "Missing introduction links:\n" + "\n".join(missing)
PY
```

Expected: FAIL with an assertion listing 16 missing links.

- [ ] **Step 2: Insert one link after each existing Zerone line**

For each of the 16 introduction files, use an exact edit. The English pattern for each skill is:

```markdown
- [Zerone](../../zerone/<skill-name>/INSTALL-en.md)
- [InsightFlow](../../insightflow/<skill-name>/INSTALL-en.md)
```

The Chinese pattern for each skill is:

```markdown
- [Zerone](../../zerone/<skill-name>/INSTALL-zh.md)
- [InsightFlow](../../insightflow/<skill-name>/INSTALL-zh.md)
```

Substitute each actual first-batch skill name for `<skill-name>` in both the path being edited and the two Markdown
lines. Keep every other line unchanged.

- [ ] **Step 3: Verify link count, placement, targets, and scope**

Run:

```bash
python3 - <<'PY'
from pathlib import Path

skills = ("skill-market", "zhub-management", "jev-router", "obsidian-cli", "officecli", "opencli", "ego-browser", "feishu-cli")
checked = 0
for skill in skills:
    for lang in ("en", "zh"):
        path = Path(f"awesome-skills/introductions/{lang}/{skill}.md")
        lines = path.read_text().splitlines()
        zerone = f"- [Zerone](../../zerone/{skill}/INSTALL-{lang}.md)"
        insightflow = f"- [InsightFlow](../../insightflow/{skill}/INSTALL-{lang}.md)"
        assert lines.count(zerone) == 1, f"Expected one Zerone line: {path}"
        assert lines.count(insightflow) == 1, f"Expected one InsightFlow line: {path}"
        assert lines.index(insightflow) == lines.index(zerone) + 1, f"Wrong link order: {path}"
        relative = f"../../insightflow/{skill}/INSTALL-{lang}.md"
        assert (path.parent / relative).resolve().is_file(), f"Broken link: {path}: {relative}"
        checked += 1
assert checked == 16
print("PASS: 16 introduction links are ordered and valid")
PY

git diff --name-only
```

Expected: Python prints `PASS: 16 introduction links are ordered and valid`; Git lists only the 16 intended
introduction files.

- [ ] **Step 4: Commit the introduction links**

```bash
git diff --check
git add awesome-skills/introductions/en awesome-skills/introductions/zh
git commit -m "docs(insightflow): link Agent-Ready installation guides"
```

### Task 3: Update Framework Lists and Run Final Validation

**Files:**
- Modify: `README.md:28-40`
- Modify: `README-zh.md:26-40`

**Interfaces:**
- Consumes: completed Task 1 guides and Task 2 introduction links.
- Produces: matching English and Chinese supported-framework lists containing `- **InsightFlow**` directly after
  `- **Zerone**`.

- [ ] **Step 1: Run the README preflight and verify it fails**

Run:

```bash
python3 - <<'PY'
from pathlib import Path

for name in ("README.md", "README-zh.md"):
    lines = Path(name).read_text().splitlines()
    assert "- **InsightFlow**" in lines, f"Missing InsightFlow framework entry: {name}"
PY
```

Expected: FAIL for `README.md` with `Missing InsightFlow framework entry`.

- [ ] **Step 2: Add the framework entry to both README files**

In each README, replace this exact single line in the supported-framework list:

```markdown
- **Zerone**
```

with:

```markdown
- **Zerone**
- **InsightFlow**
```

Do not change the Agent-Ready table or skill-list tables.

- [ ] **Step 3: Run the complete acceptance check**

The script first executes the shared Task 1 guide acceptance contract embedded in this plan, then validates
navigation. This keeps the CLI contract in one place instead of duplicating it at branch level.

```bash
python3 - <<'PY'
from pathlib import Path
import re

def run_guide_contract() -> None:
    plan_text = Path("docs/superpowers/plans/2026-12-12-insightflow.md").read_text()
    blocks = []
    current = None
    for line in plan_text.splitlines():
        if line == "```bash":
            assert current is None, "Nested Bash fence"
            current = []
        elif line == "```" and current is not None:
            blocks.append("\n".join(current))
            current = None
        elif current is not None:
            current.append(line)
    assert current is None, "Unclosed Bash fence"
    for block in blocks:
        match = re.search(r"python3 - <<'PY'\n(.*?)\nPY(?:\n|$)", block, re.DOTALL)
        if match and re.search(r"(?m)^def verify_cli_guide\(", match.group(1)) and 'print("PASS: 16 InsightFlow' in match.group(1):
            exec(compile(match.group(1), "insightflow-guide-contract", "exec"), {})
            return
    raise AssertionError("Shared Task 1 guide contract not found")

run_guide_contract()
skills = ("skill-market", "zhub-management", "jev-router", "obsidian-cli", "officecli", "opencli", "ego-browser", "feishu-cli")
for name in ("README.md", "README-zh.md"):
    lines = Path(name).read_text().splitlines()
    assert lines.count("- **Zerone**") == 1, name
    assert lines.count("- **InsightFlow**") == 1, name
    assert lines.index("- **InsightFlow**") == lines.index("- **Zerone**") + 1, name

for skill in skills:
    for lang in ("en", "zh"):
        guide = Path(f"awesome-skills/insightflow/{skill}/INSTALL-{lang}.md")
        assert guide.is_file(), guide
        intro = Path(f"awesome-skills/introductions/{lang}/{skill}.md")
        relative = f"../../insightflow/{skill}/INSTALL-{lang}.md"
        assert f"- [InsightFlow]({relative})" in intro.read_text(), intro
        assert (intro.parent / relative).resolve() == guide.resolve()
print("PASS: InsightFlow Agent-Ready documentation acceptance checks")
PY

git diff --check
git diff --name-only
```

Expected: Python prints `PASS: 16 InsightFlow guides satisfy standard and reviewed CLI rules` followed by
`PASS: InsightFlow Agent-Ready documentation acceptance checks`; `git diff --check` is silent; the name-only diff
lists only `README.md` and `README-zh.md` because Tasks 1 and 2 are already committed.

- [ ] **Step 4: Commit README changes and inspect the complete branch diff**

```bash
git add README.md README-zh.md
git commit -m "docs(insightflow): add supported framework entry"
git diff --check origin/main...HEAD
git diff --stat origin/main...HEAD
python3 - <<'PY'
from pathlib import Path
import subprocess

skills = ("skill-market", "zhub-management", "jev-router", "obsidian-cli", "officecli", "opencli", "ego-browser", "feishu-cli")
expected = {
    ".gitignore",
    "README.md",
    "README-zh.md",
    "docs/superpowers/specs/2026-12-12-insightflow-design.md",
    "docs/superpowers/plans/2026-12-12-insightflow.md",
}
for skill in skills:
    for lang in ("en", "zh"):
        expected.add(f"awesome-skills/insightflow/{skill}/INSTALL-{lang}.md")
        expected.add(f"awesome-skills/introductions/{lang}/{skill}.md")
actual = set(subprocess.check_output(["git", "diff", "--name-only", "origin/main...HEAD"], text=True).splitlines())
assert actual == expected, f"Scope mismatch: missing={expected - actual}, extra={actual - expected}"
assert not any(path.startswith(("awesome-skills/skills/", "agent-ready/")) for path in actual)
print("PASS: final branch scope contains exactly the 37 intended files")
PY
```

Expected final branch contents against `origin/main...HEAD`: one design document, one implementation plan,
16 InsightFlow installation guides, 16 modified introduction files, two modified README files, and the `.gitignore`
worktree-ignore entry. No files under `awesome-skills/skills/`, `agent-ready/`, or other platform directories may
appear in the diff.
