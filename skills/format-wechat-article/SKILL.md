---
name: format-wechat-article
description: Convert Markdown articles into polished standalone HTML whose rendered content can be copied into the WeChat Official Account editor. Use when a user asks to format, typeset, beautify, preview, or convert a Markdown or .md article for 微信公众号, 微信公众平台, WeChat Official Account, or 微信文章排版.
---

# Format WeChat Article

Convert Markdown into a portable HTML preview with WeChat-friendly inline styles. Keep publishing manual: generate the file, then instruct the user to copy its rendered article into the WeChat editor.

## Workflow

1. Resolve the source `.md` file and output path.
2. Select a theme:
   - Use `clean` by default.
   - Use `warm` for personal, cultural, lifestyle, or reflective writing.
   - Use `tech` for tutorials, product notes, and technical articles.
   - Follow the user's explicit theme choice over these defaults.
3. Run the bundled converter from this skill directory:

   ```bash
   python3 scripts/format_wechat_article.py \
     /path/to/article.md \
     --output /path/to/article.wechat.html \
     --theme clean
   ```

4. Treat a non-zero exit as a failed conversion. Report the error without claiming that an output was created.
5. Surface every `Warning:` line. Do not hide image or compatibility warnings.
6. Return the absolute output path and these instructions:
   - Open the HTML file in a browser.
   - Select and copy only the rendered “文章正文” region, not the HTML source.
   - Paste it into the WeChat Official Account editor.
   - Check images, links, tables, code blocks, spacing, and mobile preview before publishing.

## Supported Markdown

Expect headings, paragraphs, bold and italic text, inline code, links, images, blockquotes, ordered and unordered lists, fenced code blocks, horizontal rules, and pipe tables.

Escape raw HTML instead of executing it. Render task-list markers as ordinary list text. Preserve unsupported content as readable text whenever possible and report the converter's warnings.

## Compatibility Checks

Read [references/wechat-formatting.md](references/wechat-formatting.md) when:

- an image disappears or cannot be pasted;
- styling changes after pasting;
- the user asks whether WeChat accepts HTML;
- the article uses unusual Markdown or complex layouts;
- the user wants automatic draft upload or publishing.

Do not promise pixel-perfect preservation. WeChat may sanitize pasted markup. Do not add scripts, external stylesheets, web fonts, forms, or event-handler attributes to the generated article.

## CLI

```text
format_wechat_article.py INPUT --output OUTPUT [--theme clean|warm|tech]
```

Require Python 3 only; do not install packages for this skill.
