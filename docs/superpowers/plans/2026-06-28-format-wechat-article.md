# Format WeChat Article Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build a portable skill that converts a Markdown article into a polished standalone HTML file whose rendered article can be copied into the WeChat Official Account editor.

**Architecture:** A zero-dependency Python CLI parses a deliberately constrained Markdown subset into escaped semantic HTML, then applies theme tokens as inline styles. The skill instructions tell an agent when to run the CLI, how to report warnings, and how to guide the user through browser-to-WeChat rich-text copying.

**Tech Stack:** Python 3 standard library, `unittest`, Markdown skill documentation, YAML metadata, JSON registry.

## Global Constraints

- Require only Python 3 and its standard library.
- Generate one standalone UTF-8 HTML file.
- Provide `clean`, `warm`, and `tech` themes.
- Do not execute raw HTML, JavaScript, or remote code.
- Do not log in to WeChat, call the WeChat API, or upload images.
- Use lowercase hyphen-case for the skill folder and name.
- Keep all article element styles inline.
- Warn that WeChat may sanitize pasted content and that images require manual verification.

---

## File Structure

- `skills/format-wechat-article/SKILL.md`: Agent-facing workflow and quality checks.
- `skills/format-wechat-article/agents/openai.yaml`: Codex UI metadata.
- `skills/format-wechat-article/scripts/format_wechat_article.py`: Markdown parser, safe renderer, themes, and CLI.
- `skills/format-wechat-article/references/wechat-formatting.md`: WeChat paste constraints and troubleshooting.
- `skills/format-wechat-article/tests/test_format_wechat_article.py`: Standard-library regression tests.
- `README.md`: Top-level discovery and installation instructions.
- `skills/README.md`: Skill directory index.
- `registry/skills.json`: Machine-readable skill registration.

### Task 1: Scaffold the Skill and Define Converter Behavior

**Files:**

- Create: `skills/format-wechat-article/SKILL.md`
- Create: `skills/format-wechat-article/agents/openai.yaml`
- Create: `skills/format-wechat-article/scripts/format_wechat_article.py`
- Create: `skills/format-wechat-article/references/wechat-formatting.md`
- Create: `skills/format-wechat-article/tests/test_format_wechat_article.py`

**Interfaces:**

- Consumes: Markdown text as `str`, a theme name in `{"clean", "warm", "tech"}`, and file paths from CLI arguments.
- Produces: `convert_markdown(markdown: str, theme: str) -> ConversionResult`.
- Produces: `ConversionResult(html: str, warnings: tuple[str, ...])`.
- Produces: CLI `main(argv: Sequence[str] | None = None) -> int`.

- [ ] **Step 1: Initialize the skill**

Run:

```bash
python3 /Users/ligd/.codex/skills/.system/skill-creator/scripts/init_skill.py \
  format-wechat-article \
  --path skills \
  --resources scripts,references \
  --interface display_name="Format WeChat Article" \
  --interface short_description="Turn Markdown into polished WeChat-ready HTML" \
  --interface default_prompt="Use $format-wechat-article to turn my Markdown article into polished HTML for the WeChat editor."
mkdir -p skills/format-wechat-article/tests
```

Expected: the skill directory contains `SKILL.md`, `agents/openai.yaml`, `scripts/`, `references/`, and `tests/`.

- [ ] **Step 2: Write failing parser and safety tests**

Create `skills/format-wechat-article/tests/test_format_wechat_article.py` with imports that load the script by path and tests equivalent to:

```python
class ConverterTests(unittest.TestCase):
    def test_renders_supported_blocks_with_inline_styles(self):
        source = """# 标题

正文有 **粗体**、[链接](https://example.com)。

> 引用

- 第一项
- 第二项

```python
print("hello")
```

| 名称 | 值 |
| --- | --- |
| 示例 | 42 |
"""
        result = MODULE.convert_markdown(source, "clean")
        self.assertIn("<h1 style=", result.html)
        self.assertIn("<strong style=", result.html)
        self.assertIn("<blockquote style=", result.html)
        self.assertIn("<ul style=", result.html)
        self.assertIn("<pre style=", result.html)
        self.assertIn("<table style=", result.html)
        self.assertNotIn("<script", result.html.lower())

    def test_escapes_raw_html_and_rejects_unsafe_links(self):
        source = '<script>alert(1)</script> [bad](javascript:alert(1))'
        result = MODULE.convert_markdown(source, "clean")
        self.assertIn("&lt;script&gt;", result.html)
        self.assertNotIn('href="javascript:', result.html)
        self.assertTrue(any("unsafe link" in item.lower() for item in result.warnings))

    def test_each_theme_is_deterministic(self):
        for theme in ("clean", "warm", "tech"):
            first = MODULE.convert_markdown("# Title", theme)
            second = MODULE.convert_markdown("# Title", theme)
            self.assertEqual(first, second)

    def test_local_image_emits_warning(self):
        result = MODULE.convert_markdown("![图](./cover.png)", "clean")
        self.assertTrue(any("local image" in item.lower() for item in result.warnings))
```

- [ ] **Step 3: Run tests to verify they fail**

Run:

```bash
python3 -m unittest discover -s skills/format-wechat-article/tests -v
```

Expected: FAIL because `format_wechat_article.py` does not yet define `convert_markdown`.

- [ ] **Step 4: Commit the behavioral contract**

```bash
git add skills/format-wechat-article
git commit -m "test: define WeChat article converter behavior"
```

### Task 2: Implement the Safe Markdown-to-HTML Converter

**Files:**

- Modify: `skills/format-wechat-article/scripts/format_wechat_article.py`
- Modify: `skills/format-wechat-article/tests/test_format_wechat_article.py`

**Interfaces:**

- Consumes: `convert_markdown(markdown: str, theme: str)`.
- Produces: immutable `ConversionResult`.
- Produces: `render_inline(text: str, warnings: list[str]) -> str`.
- Produces: `render_document(article_html: str, theme: Theme) -> str`.

- [ ] **Step 1: Implement theme tokens and result types**

Define frozen dataclasses:

```python
@dataclass(frozen=True)
class Theme:
    name: str
    accent: str
    text: str
    muted: str
    surface: str
    border: str
    font_family: str

@dataclass(frozen=True)
class ConversionResult:
    html: str
    warnings: tuple[str, ...]
```

Define a `THEMES` mapping with distinct values for `clean`, `warm`, and `tech`. Validate the theme before parsing and raise `ValueError("unknown theme: ...")` for invalid names.

- [ ] **Step 2: Implement safe inline rendering**

Escape user text with `html.escape`. Recognize code spans, emphasis, strong text, links, and images after escaping unsafe raw HTML. Allow link schemes `http`, `https`, and `mailto`; render links with other schemes as plain text and append an `Unsafe link omitted: <url>` warning. Allow preview rendering of `http`, `https`, and relative image sources; warn for local, data-URL, and unsupported image sources.

- [ ] **Step 3: Implement block parsing**

Use a line-oriented state machine to render:

- ATX headings `#` through `######`;
- paragraphs separated by blank lines;
- `>` blockquotes;
- `-`, `*`, and `+` unordered lists;
- numeric ordered lists;
- triple-backtick fenced code blocks;
- GitHub-style pipe tables with a delimiter row;
- `---`, `***`, and `___` horizontal rules.

Close list, quote, paragraph, table, and code states explicitly at blank lines and end-of-file. Every emitted article tag must have a `style` attribute derived from the selected theme.

- [ ] **Step 4: Render the standalone document**

Generate:

```html
<!doctype html>
<html lang="zh-CN">
  <head>...</head>
  <body>
    <aside contenteditable="false">复制下方“文章正文”区域的渲染效果，而不是 HTML 源码。</aside>
    <main>
      <div contenteditable="false">文章正文</div>
      <article id="wechat-article" style="...">...</article>
    </main>
  </body>
</html>
```

Use only local markup and inline styles for article content. Do not emit `<script>`, event-handler attributes, `<style>` inside the article, external stylesheets, or web-font requests.

- [ ] **Step 5: Implement the CLI**

Use `argparse`:

```text
format_wechat_article.py INPUT --output OUTPUT [--theme clean|warm|tech]
```

Read UTF-8 input, call `convert_markdown`, write UTF-8 output, print `Created <path>` to stdout, and print each warning as `Warning: <message>` to stderr. Return exit code `2` for a missing/non-file input, invalid UTF-8, unknown theme, or write failure.

- [ ] **Step 6: Run tests and inspect a fixture**

Run:

```bash
python3 -m unittest discover -s skills/format-wechat-article/tests -v
python3 skills/format-wechat-article/scripts/format_wechat_article.py \
  docs/superpowers/specs/2026-06-28-format-wechat-article-design.md \
  --output /tmp/format-wechat-article-preview.html \
  --theme warm
rg -n '<script|javascript:|<link ' /tmp/format-wechat-article-preview.html
```

Expected: all tests PASS; the converter prints the output path; `rg` finds no unsafe runtime markup.

- [ ] **Step 7: Commit the converter**

```bash
git add skills/format-wechat-article/scripts skills/format-wechat-article/tests
git commit -m "feat: convert Markdown to WeChat-ready HTML"
```

### Task 3: Write the Skill Workflow and Compatibility Reference

**Files:**

- Modify: `skills/format-wechat-article/SKILL.md`
- Modify: `skills/format-wechat-article/agents/openai.yaml`
- Create: `skills/format-wechat-article/references/wechat-formatting.md`

**Interfaces:**

- Consumes: the CLI from Task 2.
- Produces: trigger metadata and an imperative workflow another agent can follow without repository-specific assumptions.

- [ ] **Step 1: Replace the generated SKILL.md**

Use frontmatter containing only:

```yaml
---
name: format-wechat-article
description: Convert Markdown articles into polished standalone HTML whose rendered content can be copied into the WeChat Official Account editor. Use when a user asks to format, typeset, beautify, preview, or convert a Markdown or .md article for 微信公众号, 微信公众平台, WeChat Official Account, or 微信文章排版.
---
```

Document this exact workflow:

1. Resolve the Markdown input and output paths.
2. Select `clean` by default; use `warm` for personal/lifestyle writing and `tech` for technical content when the user requests or context strongly indicates it.
3. Run `scripts/format_wechat_article.py`.
4. Surface every warning.
5. Tell the user to open the file, copy the rendered article region, paste it into WeChat, and verify images and mobile preview.
6. Read `references/wechat-formatting.md` when images fail, styling changes after paste, or the user asks about compatibility.

- [ ] **Step 2: Write the compatibility reference**

Explain:

- copying rendered browser content versus copying HTML source;
- why all article styling is inline;
- why JavaScript and raw HTML are excluded;
- external and local image limitations;
- recommended pre-publish checks for headings, lists, code, tables, links, images, and mobile preview;
- the separate WeChat draft API path as explicitly out of scope.

- [ ] **Step 3: Regenerate and inspect UI metadata**

Run:

```bash
python3 /Users/ligd/.codex/skills/.system/skill-creator/scripts/generate_openai_yaml.py \
  skills/format-wechat-article \
  --interface display_name="Format WeChat Article" \
  --interface short_description="Turn Markdown into polished WeChat-ready HTML" \
  --interface default_prompt="Use $format-wechat-article to turn my Markdown article into polished HTML for the WeChat editor."
```

Expected: `agents/openai.yaml` contains quoted strings and the default prompt explicitly names `$format-wechat-article`.

- [ ] **Step 4: Validate skill metadata**

Run:

```bash
python3 /Users/ligd/.codex/skills/.system/skill-creator/scripts/quick_validate.py \
  skills/format-wechat-article
```

Expected: `Skill is valid!`

- [ ] **Step 5: Commit the skill documentation**

```bash
git add skills/format-wechat-article/SKILL.md \
  skills/format-wechat-article/agents/openai.yaml \
  skills/format-wechat-article/references/wechat-formatting.md
git commit -m "docs: add WeChat formatting skill workflow"
```

### Task 4: Register and Verify the Complete Skill

**Files:**

- Modify: `README.md`
- Modify: `skills/README.md`
- Modify: `registry/skills.json`

**Interfaces:**

- Consumes: the completed `format-wechat-article` package.
- Produces: public discovery and installation metadata.

- [ ] **Step 1: Add public documentation**

Add `format-wechat-article` to:

- the top-level Quick Start commands;
- the “What To Use When” table;
- an “Article Publishing Skills” subsection under Included Skills;
- `skills/README.md` in alphabetical order.

Use the installation command:

```bash
npx skills add gdli6177/gd-powers@format-wechat-article
```

- [ ] **Step 2: Add the registry entry**

Insert this object into `registry/skills.json` in alphabetical order by `name`:

```json
{
  "name": "format-wechat-article",
  "path": "skills/format-wechat-article",
  "description": "Convert Markdown into polished HTML for the WeChat Official Account editor.",
  "install": "npx skills add gdli6177/gd-powers@format-wechat-article"
}
```

- [ ] **Step 3: Run complete verification**

Run:

```bash
python3 -m unittest discover -s skills/format-wechat-article/tests -v
python3 /Users/ligd/.codex/skills/.system/skill-creator/scripts/quick_validate.py \
  skills/format-wechat-article
python3 -m json.tool registry/skills.json >/dev/null
git diff --check
```

Expected: all tests PASS, skill validation succeeds, JSON parsing succeeds, and `git diff --check` prints nothing.

- [ ] **Step 4: Perform the manual output check**

Open `/tmp/format-wechat-article-preview.html` in a browser and verify:

- the instruction banner is visually separate from the article;
- all three themes produce readable typography;
- headings, quote, lists, code, and tables fit a narrow mobile-like column;
- raw HTML appears as text;
- no network requests or scripts are required.

- [ ] **Step 5: Commit registration**

```bash
git add README.md skills/README.md registry/skills.json
git commit -m "docs: register WeChat article formatting skill"
```

## Completion Check

Run:

```bash
git status --short
git log -4 --oneline
```

Expected: no uncommitted implementation files remain, and the latest commits correspond to tests, converter, skill workflow, and registration.
