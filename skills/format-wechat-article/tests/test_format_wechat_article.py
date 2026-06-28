from __future__ import annotations

import importlib.util
import sys
import unittest
from pathlib import Path


SCRIPT_PATH = (
    Path(__file__).resolve().parents[1] / "scripts" / "format_wechat_article.py"
)
SPEC = importlib.util.spec_from_file_location("format_wechat_article", SCRIPT_PATH)
assert SPEC is not None and SPEC.loader is not None
MODULE = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = MODULE
SPEC.loader.exec_module(MODULE)


class ConverterTests(unittest.TestCase):
    def test_renders_supported_blocks_with_inline_styles(self) -> None:
        source = '''# 标题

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
'''
        result = MODULE.convert_markdown(source, "clean")

        self.assertIn("<h1 style=", result.html)
        self.assertIn("<strong style=", result.html)
        self.assertIn("<blockquote style=", result.html)
        self.assertIn("<ul style=", result.html)
        self.assertIn("<pre style=", result.html)
        self.assertIn("<table style=", result.html)
        self.assertNotIn("<script", result.html.lower())

    def test_escapes_raw_html_and_rejects_unsafe_links(self) -> None:
        source = '<script>alert(1)</script> [bad](javascript:alert(1))'

        result = MODULE.convert_markdown(source, "clean")

        self.assertIn("&lt;script&gt;", result.html)
        self.assertNotIn('href="javascript:', result.html)
        self.assertTrue(
            any("unsafe link" in item.lower() for item in result.warnings)
        )

    def test_each_theme_is_deterministic(self) -> None:
        for theme in ("clean", "warm", "tech"):
            with self.subTest(theme=theme):
                first = MODULE.convert_markdown("# Title", theme)
                second = MODULE.convert_markdown("# Title", theme)
                self.assertEqual(first, second)

    def test_local_image_emits_warning(self) -> None:
        result = MODULE.convert_markdown("![图](./cover.png)", "clean")

        self.assertTrue(
            any("local image" in item.lower() for item in result.warnings)
        )

    def test_raw_html_is_escaped_and_emits_warning(self) -> None:
        result = MODULE.convert_markdown("<section>正文</section>", "clean")

        self.assertIn("&lt;section&gt;", result.html)
        self.assertTrue(
            any("raw html" in item.lower() for item in result.warnings)
        )

    def test_task_list_emits_compatibility_warning(self) -> None:
        result = MODULE.convert_markdown("- [ ] 待办事项", "clean")

        self.assertTrue(
            any("task list" in item.lower() for item in result.warnings)
        )


if __name__ == "__main__":
    unittest.main()
