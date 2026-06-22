# GD Powers

GD Powers is a shareable collection of skills and agent workflow patterns for Codex, Claude Code, and skill-based agent runtimes.

Here, "powers" means reusable agent capabilities: the practical pieces around an agent workflow.

- skills: reusable `SKILL.md` packages
- subagents: role definitions for maker/checker/reviewer agents
- MCP servers: integration notes and server templates
- loops: loop engineering blueprints for repeated agent work
- prompts: durable prompts that are not yet full skills
- examples: small end-to-end examples showing how to combine the pieces

## Install With Codex

This repository is shaped as a Codex plugin. After publishing it to GitHub, install it from the plugin source supported by your Codex environment.

For local development, point Codex at this repository as a local plugin. The plugin manifest is:

```text
.codex-plugin/plugin.json
```

Codex should discover skills from:

```text
skills/
```

## Use With Claude Code

Claude Code users can copy or symlink individual skill folders from `skills/` into their Claude skills directory, and adapt subagent templates from `subagents/templates/` into their Claude agent directory.

Each skill is self-contained and should include a `SKILL.md` file at its root.

## Use With find-skills / npx skills

The repo keeps skills in the conventional multi-skill layout:

```text
skills/<skill-name>/SKILL.md
```

After this repo is public, users should be able to install individual skills by GitHub source using the Skills CLI pattern, for example:

```bash
npx skills add <github-owner>/gd-powers@loop-engineering-generator
```

Replace `<github-owner>` with the actual GitHub owner after publishing.

## Included Skills

### Founder Growth Skills

- `find-painful-customers`: Identify painful customer segments, buyer signals, and where to find first users.
- `rank-cold-start-opportunities`: Rank Reddit posts, communities, complaints, and candidate leads worth engaging today.
- `write-helpful-first-outreach`: Draft helpful-first Reddit replies, community comments, DMs, or emails without sounding spammy.

### Agent Workflow Skills

- `loop-engineering-generator`: Design verifiable agent loops for repeated project tasks.

## Repository Contract

This repo should stay installable and readable. Prefer small, complete capabilities over big vague collections. A new contribution should normally include one of:

- a complete skill under `skills/<name>/SKILL.md`
- a subagent definition under `subagents/`
- an MCP server example or integration note under `mcp-servers/`
- a loop blueprint under `loops/`
- an example that combines existing pieces

## Status

Early public scaffold. Current capabilities cover loop engineering and indie-founder customer discovery/outreach.
