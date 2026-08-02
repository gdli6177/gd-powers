# GD Powers Context

## Language

**GD Powers**:
The independent repository that owns reusable Agent capabilities across projects and runtimes.
_Avoid_: workspace control repository, project-specific skill folder

**Capability**:
A portable unit that improves how an Agent performs a recurring class of work. A capability may be a skill, subagent template, MCP note, loop blueprint, or durable prompt.
_Avoid_: runtime configuration copy, one-off project instruction

**Skill**:
A self-contained `skills/<name>/SKILL.md` package with public frontmatter and a focused workflow. Its directory is the authoritative source; installed runtime copies are distributions, not owners.
_Avoid_: prompt snippet, duplicated per-Agent behavior source

**Registry**:
`registry/skills.json`, the installable skill index that must stay aligned with authoritative skill directories.
_Avoid_: workspace member registry, task status database

**Validation Entry**:
`scripts/validate.sh`, which checks plugin JSON, registry JSON, and required skill frontmatter. `scripts/workspace-verify` exposes it through the common member interface.
_Avoid_: semantic quality review, runtime-specific hook

**Knowledge Outbox**:
`docs/knowledge-outbox/`, containing only durable evidence-backed lessons produced while developing capabilities.
_Avoid_: changelog, release notes, automatic task journal
