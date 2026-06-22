# Use With Claude Code

Claude Code can use the reusable pieces in this repo even when it does not consume the Codex plugin manifest directly.

Recommended approach:

1. Copy or symlink individual folders from `skills/` into your Claude Code skills directory.
2. Adapt files from `subagents/templates/` into your Claude Code subagent directory.
3. Keep local credentials and runtime state outside this repository.

Each skill should remain self-contained so users can install only what they need.
