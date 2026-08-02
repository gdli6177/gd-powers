# AGENTS.md - GD Powers

This repository packages reusable agent capabilities for Codex, Claude Code, and skill-based runtimes.

## Mission

Make practical agent workflow pieces portable:

- skills that can be installed or copied independently
- subagent definitions that separate roles such as maker, checker, reviewer, researcher, and planner
- MCP integration notes and templates
- loop engineering blueprints for repeated agent work
- examples that show complete usage patterns

## Rules For Agents

1. Keep every capability self-contained.
2. Prefer one small skill over one giant skill.
3. Do not add secrets, private endpoints, tokens, or machine-specific paths.
4. Put reusable skills in `skills/<skill-name>/SKILL.md`.
5. Put subagent definitions or templates in `subagents/`.
6. Put MCP server examples and notes in `mcp-servers/`.
7. Put reusable loop specs in `loops/`.
8. Update `README.md` and `registry/skills.json` when adding or renaming a skill.
9. Validate plugin and skill metadata before claiming the repo is installable.
10. Keep examples runnable or clearly marked as illustrative.

## Compatibility Targets

- Codex plugin discovery through `.codex-plugin/plugin.json`.
- Codex and Claude-style skills through `skills/<skill-name>/SKILL.md`.
- Skills CLI / find-skills compatibility through a conventional multi-skill repository layout.

## Naming

Use lowercase hyphen-case for skill, subagent, MCP, and loop names.

## Knowledge Impact Check

Before completing a task, silently classify its durable knowledge impact as `none` or `candidate`. Use `candidate` only for an evidence-backed capability design, validation lesson, compatibility decision, or reusable workflow insight that would otherwise require future reinvestigation. Put candidates in `docs/knowledge-outbox/`; routine skill edits are `none`.

<!-- gdw:managed:start -->
## Workspace Integration

- Workspace protocol: `../../AGENTS.md`
- Verification entry: `./scripts/workspace-verify`
- Knowledge route: `KNOWLEDGE.md`
<!-- gdw:managed:end -->
