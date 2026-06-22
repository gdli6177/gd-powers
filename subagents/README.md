# Subagents

Subagents define specialized roles that can be used inside larger agent workflows.

Useful role split:

- maker: creates the artifact
- checker: verifies against acceptance criteria
- researcher: gathers evidence and sources
- reviewer: finds risks, regressions, and missing tests
- planner: decomposes work into executable steps

Keep each subagent narrow. The more power it has, the clearer its boundaries and escalation rules should be.
