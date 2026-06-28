#!/usr/bin/env python3
"""Convert Markdown articles into WeChat-friendly standalone HTML."""

from __future__ import annotations

import argparse
import html
import re
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Sequence
from urllib.parse import urlsplit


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


THEMES = {
    "clean": Theme(
        name="clean",
        accent="#2563eb",
        text="#1f2937",
        muted="#6b7280",
        surface="#f8fafc",
        border="#dbe4ee",
        font_family=(
            "-apple-system,BlinkMacSystemFont,'Segoe UI','PingFang SC',"
            "'Hiragino Sans GB','Microsoft YaHei',sans-serif"
        ),
    ),
    "warm": Theme(
        name="warm",
        accent="#b45309",
        text="#3f352f",
        muted="#826f63",
        surface="#fff8ed",
        border="#ead7bf",
        font_family=(
            "'Iowan Old Style','Songti SC','Noto Serif CJK SC',"
            "'Microsoft YaHei',serif"
        ),
    ),
    "tech": Theme(
        name="tech",
        accent="#0f766e",
        text="#172b35",
        muted="#58717b",
        surface="#eef7f6",
        border="#bcd9d5",
        font_family=(
            "-apple-system,BlinkMacSystemFont,'Segoe UI','PingFang SC',"
            "'Microsoft YaHei',sans-serif"
        ),
    ),
}


def _warn(warnings: list[str], message: str) -> None:
    if message not in warnings:
        warnings.append(message)


def _scheme(url: str) -> str:
    return urlsplit(url.strip()).scheme.lower()


def _render_image(alt: str, url: str, theme: Theme, warnings: list[str]) -> str:
    clean_url = html.unescape(url.strip())
    scheme = _scheme(clean_url)
    if scheme == "data":
        _warn(warnings, f"Data URL image omitted: {clean_url[:48]}")
        return html.escape(alt)
    if scheme not in ("", "http", "https"):
        _warn(warnings, f"Unsupported image source omitted: {clean_url}")
        return html.escape(alt)
    if scheme == "":
        _warn(warnings, f"Local image requires manual upload in WeChat: {clean_url}")
    else:
        _warn(
            warnings,
            f"External image may require manual upload in WeChat: {clean_url}",
        )
    return (
        f'<img src="{html.escape(clean_url, quote=True)}" '
        f'alt="{html.escape(alt, quote=True)}" '
        'style="display:block;max-width:100%;height:auto;margin:24px auto;'
        f'border-radius:8px;border:1px solid {theme.border};">'
    )


def _render_link(label: str, url: str, theme: Theme, warnings: list[str]) -> str:
    clean_url = html.unescape(url.strip())
    if _scheme(clean_url) not in ("http", "https", "mailto"):
        _warn(warnings, f"Unsafe link omitted: {clean_url}")
        return html.escape(label)
    return (
        f'<a href="{html.escape(clean_url, quote=True)}" '
        f'style="color:{theme.accent};text-decoration:none;'
        f'border-bottom:1px solid {theme.accent};">{html.escape(label)}</a>'
    )


def render_inline(text: str, theme: Theme, warnings: list[str]) -> str:
    tokens: list[str] = []

    def stash(value: str) -> str:
        tokens.append(value)
        return f"\x00{len(tokens) - 1}\x00"

    def code_replacement(match: re.Match[str]) -> str:
        value = html.escape(match.group(1))
        return stash(
            '<code style="font-family:SFMono-Regular,Consolas,monospace;'
            f'font-size:0.9em;color:{theme.accent};background:{theme.surface};'
            f'padding:2px 5px;border-radius:4px;">{value}</code>'
        )

    def image_replacement(match: re.Match[str]) -> str:
        return stash(_render_image(match.group(1), match.group(2), theme, warnings))

    def link_replacement(match: re.Match[str]) -> str:
        return stash(_render_link(match.group(1), match.group(2), theme, warnings))

    rendered = re.sub(r"`([^`\n]+)`", code_replacement, text)
    rendered = re.sub(r"!\[([^\]]*)\]\(([^)\s]+)(?:\s+['\"][^'\"]*['\"])?\)", image_replacement, rendered)
    rendered = re.sub(r"\[([^\]]+)\]\(([^)\s]+)(?:\s+['\"][^'\"]*['\"])?\)", link_replacement, rendered)
    rendered = html.escape(rendered)
    rendered = re.sub(
        r"\*\*(.+?)\*\*|__(.+?)__",
        lambda match: (
            f'<strong style="font-weight:700;color:{theme.text};">'
            f"{match.group(1) or match.group(2)}</strong>"
        ),
        rendered,
    )
    rendered = re.sub(
        r"(?<!\*)\*([^*\n]+)\*(?!\*)|(?<!_)_([^_\n]+)_(?!_)",
        lambda match: (
            f'<em style="font-style:italic;color:{theme.text};">'
            f"{match.group(1) or match.group(2)}</em>"
        ),
        rendered,
    )
    for index, value in enumerate(tokens):
        rendered = rendered.replace(f"\x00{index}\x00", value)
    return rendered


def _heading_style(level: int, theme: Theme) -> str:
    sizes = {1: 30, 2: 25, 3: 21, 4: 18, 5: 16, 6: 15}
    margins = {1: "42px 0 24px", 2: "36px 0 20px", 3: "30px 0 16px"}
    decoration = (
        f"padding-bottom:10px;border-bottom:2px solid {theme.accent};"
        if level == 2
        else ""
    )
    return (
        f"margin:{margins.get(level, '24px 0 12px')};"
        f"font-size:{sizes[level]}px;line-height:1.35;font-weight:700;"
        f"color:{theme.text};letter-spacing:0.01em;{decoration}"
    )


def _split_table_row(line: str) -> list[str]:
    return [cell.strip() for cell in line.strip().strip("|").split("|")]


def _is_table_delimiter(line: str) -> bool:
    cells = _split_table_row(line)
    return bool(cells) and all(re.fullmatch(r":?-{3,}:?", cell) for cell in cells)


def _is_horizontal_rule(line: str) -> bool:
    compact = line.replace(" ", "")
    return compact in {"---", "***", "___"}


def _is_block_start(lines: list[str], index: int) -> bool:
    line = lines[index]
    stripped = line.strip()
    if not stripped:
        return True
    if re.match(r"^#{1,6}\s+", stripped):
        return True
    if stripped.startswith("```") or stripped.startswith(">"):
        return True
    if re.match(r"^[-+*]\s+", stripped) or re.match(r"^\d+[.)]\s+", stripped):
        return True
    if _is_horizontal_rule(stripped):
        return True
    return (
        "|" in stripped
        and index + 1 < len(lines)
        and _is_table_delimiter(lines[index + 1])
    )


def _render_article(markdown: str, theme: Theme, warnings: list[str]) -> str:
    lines = markdown.replace("\r\n", "\n").replace("\r", "\n").split("\n")
    output: list[str] = []
    index = 0
    paragraph_style = (
        f"margin:0 0 18px;font-size:16px;line-height:1.9;color:{theme.text};"
        "letter-spacing:0.02em;text-align:justify;"
    )

    while index < len(lines):
        stripped = lines[index].strip()
        if not stripped:
            index += 1
            continue

        fence = re.match(r"^```(.*)$", stripped)
        if fence:
            language = fence.group(1).strip()
            code_lines: list[str] = []
            index += 1
            while index < len(lines) and not lines[index].strip().startswith("```"):
                code_lines.append(lines[index])
                index += 1
            if index == len(lines):
                _warn(warnings, "Unclosed fenced code block was closed at end of file.")
            else:
                index += 1
            language_label = (
                f'<span style="display:block;margin-bottom:8px;color:{theme.muted};'
                f'font-size:12px;">{html.escape(language)}</span>'
                if language
                else ""
            )
            output.append(
                f'<pre style="margin:22px 0;padding:18px;overflow-x:auto;'
                f'white-space:pre-wrap;word-break:break-word;background:{theme.surface};'
                f'border:1px solid {theme.border};border-radius:8px;line-height:1.65;">'
                f'{language_label}<code style="font-family:SFMono-Regular,Consolas,'
                f'monospace;font-size:13px;color:{theme.text};">'
                f"{html.escape(chr(10).join(code_lines))}</code></pre>"
            )
            continue

        heading = re.match(r"^(#{1,6})\s+(.+)$", stripped)
        if heading:
            level = len(heading.group(1))
            output.append(
                f'<h{level} style="{_heading_style(level, theme)}">'
                f"{render_inline(heading.group(2), theme, warnings)}</h{level}>"
            )
            index += 1
            continue

        if _is_horizontal_rule(stripped):
            output.append(
                f'<hr style="margin:32px auto;border:0;border-top:1px solid '
                f'{theme.border};width:72%;">'
            )
            index += 1
            continue

        if stripped.startswith(">"):
            quote_lines: list[str] = []
            while index < len(lines) and lines[index].strip().startswith(">"):
                quote_lines.append(lines[index].strip()[1:].lstrip())
                index += 1
            quote = "<br>".join(
                render_inline(line, theme, warnings) for line in quote_lines
            )
            output.append(
                f'<blockquote style="margin:22px 0;padding:16px 18px;'
                f'background:{theme.surface};border-left:4px solid {theme.accent};'
                f'color:{theme.muted};font-size:15px;line-height:1.8;">{quote}</blockquote>'
            )
            continue

        list_match = re.match(r"^([-+*])\s+(.+)$", stripped)
        ordered_match = re.match(r"^\d+[.)]\s+(.+)$", stripped)
        if list_match or ordered_match:
            ordered = ordered_match is not None
            tag = "ol" if ordered else "ul"
            items: list[str] = []
            pattern = r"^\d+[.)]\s+(.+)$" if ordered else r"^[-+*]\s+(.+)$"
            while index < len(lines):
                item = re.match(pattern, lines[index].strip())
                if not item:
                    break
                value = item.group(1) if ordered else item.group(1)
                if not ordered:
                    value = re.sub(r"^[-+*]\s+", "", lines[index].strip())
                items.append(render_inline(value, theme, warnings))
                index += 1
            list_items = "".join(
                f'<li style="margin:7px 0;padding-left:3px;">{item}</li>'
                for item in items
            )
            output.append(
                f'<{tag} style="margin:16px 0 20px;padding-left:28px;'
                f'color:{theme.text};font-size:16px;line-height:1.8;">'
                f"{list_items}</{tag}>"
            )
            continue

        if (
            "|" in stripped
            and index + 1 < len(lines)
            and _is_table_delimiter(lines[index + 1])
        ):
            headers = _split_table_row(stripped)
            index += 2
            rows: list[list[str]] = []
            while index < len(lines) and "|" in lines[index] and lines[index].strip():
                rows.append(_split_table_row(lines[index]))
                index += 1
            head_html = "".join(
                f'<th style="padding:10px 12px;text-align:left;font-weight:700;'
                f'background:{theme.surface};border:1px solid {theme.border};">'
                f"{render_inline(cell, theme, warnings)}</th>"
                for cell in headers
            )
            body_html = ""
            for row in rows:
                cells = row + [""] * max(0, len(headers) - len(row))
                body_html += "<tr>" + "".join(
                    f'<td style="padding:10px 12px;border:1px solid {theme.border};'
                    f'vertical-align:top;">{render_inline(cell, theme, warnings)}</td>'
                    for cell in cells[: len(headers)]
                ) + "</tr>"
            output.append(
                f'<div style="margin:22px 0;overflow-x:auto;"><table style="'
                f'width:100%;border-collapse:collapse;color:{theme.text};'
                f'font-size:14px;line-height:1.6;"><thead><tr>{head_html}</tr></thead>'
                f"<tbody>{body_html}</tbody></table></div>"
            )
            continue

        paragraph_lines = [stripped]
        index += 1
        while index < len(lines) and not _is_block_start(lines, index):
            paragraph_lines.append(lines[index].strip())
            index += 1
        paragraph = " ".join(paragraph_lines)
        output.append(
            f'<p style="{paragraph_style}">'
            f"{render_inline(paragraph, theme, warnings)}</p>"
        )

    return "\n".join(output)


def _render_document(article_html: str, theme: Theme) -> str:
    body_style = (
        f"margin:0;background:#eef1f4;color:{theme.text};"
        f"font-family:{theme.font_family};"
    )
    article_style = (
        f"box-sizing:border-box;max-width:720px;margin:0 auto;padding:42px 34px;"
        f"background:#ffffff;color:{theme.text};font-family:{theme.font_family};"
        "word-break:break-word;"
    )
    return f"""<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width,initial-scale=1">
  <title>WeChat Article Preview</title>
</head>
<body style="{body_style}">
  <aside contenteditable="false" style="box-sizing:border-box;max-width:720px;margin:24px auto 12px;padding:14px 18px;background:#fff7d6;border:1px solid #e8cf77;border-radius:8px;color:#594a1b;font-size:14px;line-height:1.6;">
    使用说明：复制下方“文章正文”区域的渲染效果，而不是 HTML 源码；粘贴到公众号后请检查图片和手机预览。
  </aside>
  <main style="max-width:720px;margin:0 auto 36px;">
    <div contenteditable="false" style="padding:10px 4px;color:#667085;font-size:13px;">文章正文</div>
    <article id="wechat-article" style="{article_style}">
{article_html}
    </article>
  </main>
</body>
</html>
"""


def convert_markdown(markdown: str, theme: str = "clean") -> ConversionResult:
    if theme not in THEMES:
        raise ValueError(f"unknown theme: {theme}")
    warnings: list[str] = []
    if re.search(r"</?[A-Za-z][^>]*>", markdown):
        _warn(warnings, "Raw HTML was escaped for safe preview and WeChat copying.")
    if re.search(r"(?m)^\s*[-+*]\s+\[[ xX]\]\s+", markdown):
        _warn(
            warnings,
            "Task list markers are rendered as plain list text for WeChat compatibility.",
        )
    selected_theme = THEMES[theme]
    article_html = _render_article(markdown, selected_theme, warnings)
    return ConversionResult(
        html=_render_document(article_html, selected_theme),
        warnings=tuple(warnings),
    )


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Convert Markdown into standalone HTML for the WeChat editor."
    )
    parser.add_argument("input", type=Path, help="UTF-8 Markdown input file")
    parser.add_argument(
        "--output",
        "-o",
        required=True,
        type=Path,
        help="HTML output file",
    )
    parser.add_argument(
        "--theme",
        choices=tuple(THEMES),
        default="clean",
        help="Visual theme (default: clean)",
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = _build_parser().parse_args(argv)
    if not args.input.is_file():
        print(f"Error: input is not a file: {args.input}", file=sys.stderr)
        return 2
    try:
        source = args.input.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        print(f"Error: input is not valid UTF-8: {args.input}", file=sys.stderr)
        return 2
    except OSError as error:
        print(f"Error: unable to read input: {error}", file=sys.stderr)
        return 2

    result = convert_markdown(source, args.theme)
    try:
        args.output.write_text(result.html, encoding="utf-8")
    except OSError as error:
        print(f"Error: unable to write output: {error}", file=sys.stderr)
        return 2

    print(f"Created {args.output}")
    for warning in result.warnings:
        print(f"Warning: {warning}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
