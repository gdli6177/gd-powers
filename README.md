# GD Powers

GD Powers is a shareable collection of skills and agent workflow patterns for Codex, Claude Code, and skill-based agent runtimes.

Here, "powers" means reusable agent capabilities: practical building blocks that help agents do sharper work with less repeated prompting.

- skills: reusable `SKILL.md` packages
- subagents: role definitions for maker/checker/reviewer agents
- MCP servers: integration notes and server templates
- loops: loop engineering blueprints for repeated agent work
- prompts: durable prompts that are not yet full skills
- examples: small end-to-end examples showing how to combine the pieces

## Quick Start

Install one skill:

```bash
npx skills add gdli6177/gd-powers@loop-engineering-generator
```

Or install one of the founder growth skills:

```bash
npx skills add gdli6177/gd-powers@spot-social-demand
npx skills add gdli6177/gd-powers@find-painful-customers
npx skills add gdli6177/gd-powers@rank-cold-start-opportunities
npx skills add gdli6177/gd-powers@write-helpful-first-outreach
```

Format Markdown for the WeChat Official Account editor:

```bash
npx skills add gdli6177/gd-powers@format-wechat-article
```

## What To Use When

| If you want to... | Use this skill |
| --- | --- |
| Turn Markdown into polished HTML for the WeChat editor | `format-wechat-article` |
| Inspect an X or Reddit post for evidence of a latent user need | `spot-social-demand` |
| Find who has a painful problem and may pay | `find-painful-customers` |
| Rank Reddit posts, communities, complaints, or leads worth engaging today | `rank-cold-start-opportunities` |
| Write a helpful Reddit reply, community comment, DM, or email | `write-helpful-first-outreach` |
| Turn a repeated task into a verifiable agent loop | `loop-engineering-generator` |
| Embed an in-product AI Agent module into an existing Web project | `add-agent-module` |

## Install With Codex

This repository is shaped as a Codex plugin. The plugin manifest is:

```text
.codex-plugin/plugin.json
```

The bundled skills live in:

```text
skills/
```

For local development, point Codex at this repository as a local plugin. For GitHub-backed installation, use the plugin installation flow supported by your Codex environment.

## Use With Claude Code

Claude Code users can copy or symlink individual skill folders from:

```text
skills/
```

Each skill is self-contained and should include a `SKILL.md` file at its root.

Subagent templates live in:

```text
subagents/templates/
```

## Use With find-skills / npx skills

The repo keeps skills in the conventional multi-skill layout:

```text
skills/<skill-name>/SKILL.md
```

Use `npx skills add gdli6177/gd-powers@<skill-name>` to install a specific skill.

## Included Skills

### Article Publishing Skills

- `format-wechat-article`: Convert Markdown into polished standalone HTML for copying into the WeChat Official Account editor.

### Founder Growth Skills

- `spot-social-demand`: Inspect a user-supplied X or Reddit post and reconstruct the task, obstacle, cost, workaround, and possible unmet need.
- `find-painful-customers`: Identify painful customer segments, buyer signals, and where to find first users.
- `rank-cold-start-opportunities`: Rank Reddit posts, communities, complaints, and candidate leads worth engaging today.
- `write-helpful-first-outreach`: Draft helpful-first Reddit replies, community comments, DMs, or emails without sounding spammy.

### Agent Workflow Skills

- `loop-engineering-generator`: Design verifiable agent loops for repeated project tasks.
- `add-agent-module`: Embed an in-product AI Agent module into an existing Web project—front-end executes business APIs with login state, back-end only proxies the LLM; spec-first, review-gated workflow.

## Suggested Founder Workflow

These skills are designed to compose:

```text
spot-social-demand
  -> find-painful-customers
  -> rank-cold-start-opportunities
  -> write-helpful-first-outreach
  -> loop-engineering-generator
```

Use the first four to recognize demand, find painful customers, and contact real
early users. Use `loop-engineering-generator` when the workflow becomes repeated
enough to automate safely.

## Repository Contract

This repo should stay installable and readable. Prefer small, complete capabilities over big vague collections. A new contribution should normally include one of:

- a complete skill under `skills/<name>/SKILL.md`
- a subagent definition under `subagents/`
- an MCP server example or integration note under `mcp-servers/`
- a loop blueprint under `loops/`
- an example that combines existing pieces

## Status

Early public scaffold. Current capabilities cover loop engineering and indie-founder customer discovery/outreach.
