#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

python3 -m json.tool "$ROOT/.codex-plugin/plugin.json" >/dev/null
python3 -m json.tool "$ROOT/registry/skills.json" >/dev/null

while IFS= read -r skill_file; do
  python3 - <<PYCODE
from pathlib import Path
root = Path(r"$ROOT")
path = Path(r"$skill_file")
text = path.read_text(encoding="utf-8")
if not text.startswith("---\n"):
    raise SystemExit(f"Missing YAML frontmatter: {path}")
frontmatter = text.split("---", 2)[1]
if "name:" not in frontmatter or "description:" not in frontmatter:
    raise SystemExit(f"Missing name or description in frontmatter: {path}")
print(f"OK {path.relative_to(root)}")
PYCODE
done < <(find "$ROOT/skills" -name SKILL.md -type f | sort)

echo "Validation passed."
