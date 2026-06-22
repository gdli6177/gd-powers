# Skills

Each folder in this directory should be a standalone skill:

```text
skills/<skill-name>/SKILL.md
```

A good skill includes:

- clear YAML frontmatter with `name` and `description`
- concise workflow instructions
- optional `references/`, `scripts/`, or `assets/` only when they help reuse
- no private paths, secrets, or project-only assumptions

Current skills:

- `loop-engineering-generator`: generate loop engineering blueprints for repeated agent work.
