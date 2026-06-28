# Format WeChat Article Skill Design

## Goal

Create a self-contained skill that converts a Markdown article into a polished standalone HTML file. The user opens the file in a browser, copies the rendered article body, and pastes it into the WeChat Official Account editor with formatting preserved as far as the editor allows.

## Scope

The first version will:

- accept one local Markdown file;
- generate one standalone UTF-8 HTML file;
- support headings, paragraphs, emphasis, links, images, blockquotes, ordered and unordered lists, fenced code blocks, horizontal rules, and tables;
- apply WeChat-friendly inline styles;
- provide `clean`, `warm`, and `tech` themes;
- include a visible usage note outside the copyable article area;
- emit warnings for constructs that may not survive WeChat paste;
- require only Python 3 and its standard library.

The first version will not:

- log in to or publish through the WeChat API;
- upload images to WeChat's media service;
- provide a graphical editor or live preview server;
- execute raw HTML, JavaScript, or remote code;
- promise pixel-perfect preservation after WeChat sanitizes pasted content.

## Approaches Considered

### 1. Zero-dependency Python converter — selected

Bundle a focused Markdown parser and renderer in the skill. This keeps installation portable across Codex, Claude Code, and skill-based runtimes and avoids package-manager setup. The parser will intentionally cover common article Markdown rather than every Markdown extension.

### 2. Wrapper around Pandoc

Pandoc provides broader Markdown compatibility but introduces a large external dependency that many agent environments do not have.

### 3. Node.js converter with Markdown packages

Libraries such as markdown-it offer mature parsing, but the skill would require dependency installation or vendored packages, weakening its self-contained character.

## Package Layout

```text
skills/format-wechat-article/
├── SKILL.md
├── agents/
│   └── openai.yaml
├── scripts/
│   └── format_wechat_article.py
└── references/
    └── wechat-formatting.md
```

The repository `README.md` and `registry/skills.json` will be updated as required by `AGENTS.md`.

## User Workflow

1. The agent identifies the source Markdown file and requested theme.
2. The agent runs:

   ```bash
   python3 skills/format-wechat-article/scripts/format_wechat_article.py \
     article.md \
     --output article.wechat.html \
     --theme clean
   ```

3. The script validates the input, converts Markdown to a constrained HTML structure, and applies styles directly to each element.
4. The agent reports warnings and the output path.
5. The user opens the HTML file in a browser, selects only the rendered article area, copies it, and pastes it into the WeChat editor.
6. The user checks images, links, spacing, and mobile preview before publishing.

## Rendering Design

The generated document will contain:

- a neutral browser page shell for previewing;
- a short instruction banner marked `contenteditable="false"`;
- one clearly labelled article container;
- semantic article elements with inline styles;
- no scripts, external stylesheets, web fonts, forms, or interactive elements.

Themes will be dictionaries of style tokens rather than separate templates. Shared rendering logic will combine structural styles with theme tokens. This keeps theme behavior consistent and makes future themes small additions.

Raw HTML from Markdown will be escaped rather than executed. Links will allow `http`, `https`, and `mailto`; unsafe schemes will render as text. Images will allow `http`, `https`, and relative paths in the preview, but the script will warn that local and external images may need manual upload after pasting into WeChat.

## Error Handling

The command will exit non-zero with a concise message when:

- the input file does not exist or is not a regular file;
- the theme is unknown;
- the input cannot be decoded as UTF-8;
- the output cannot be written.

Warnings will not fail conversion. They will cover raw HTML, local images, data URLs, unsupported Markdown constructs, and likely paste-compatibility issues.

## Verification

Automated checks will cover:

- CLI help and argument validation;
- conversion of a representative Markdown fixture;
- valid document structure and presence of inline styles;
- escaping of raw HTML and unsafe URLs;
- rendering of every supported block type;
- all three themes;
- deterministic output;
- skill metadata validation;
- JSON validity and sorted skill registration.

A manual browser inspection will verify that the output is readable, that the article area is easy to select, and that the standalone file has no external runtime dependency.

## Acceptance Criteria

- A user can convert a normal Markdown article with one command using only Python 3.
- The generated HTML opens locally and visibly resembles a polished WeChat article.
- Copying the rendered article, rather than its source, is explicitly explained.
- All article formatting is inline and no JavaScript is present.
- Unsupported or risky image cases produce actionable warnings.
- `SKILL.md`, `agents/openai.yaml`, `README.md`, and `registry/skills.json` are consistent and pass repository validation.
