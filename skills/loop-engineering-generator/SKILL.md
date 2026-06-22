---
name: loop-engineering-generator
description: Generate loop engineering designs for any project or recurring task. Use when the user asks to create, design, automate, schedule, or systematize an agent loop; turn a repeated workflow into an autonomous loop; define maker/checker agents, stop conditions, memory/state files, triggers, worktrees, skills, plugins/connectors, or verification gates; or produce a reusable loop blueprint for Codex, Claude Code, cron, CI, or another agent runtime.
---

# Loop Engineering Generator

## Purpose

Design a self-running agent loop that prompts agents on behalf of the user, verifies the result, records state outside the chat, and escalates when human judgment is needed.

Loop engineering is not just a bigger prompt. It is an outer control system around agents:

```text
trigger -> read state -> select work -> maker agent -> verification -> record state -> repeat or escalate
```

## Workflow

1. Identify the smallest repeatable task.
   - Prefer tasks the user has already done manually several times.
   - Reject or narrow tasks with unclear ownership, high irreversible risk, or no objective completion signal.

2. Extract the loop contract.
   - Project and task.
   - Trigger: manual, scheduled, event-driven, or run-until-done.
   - External memory: markdown state file, issue tracker, database, or queue.
   - Done condition: machine-checkable whenever possible.
   - Human escalation rule: when to stop and ask.

3. Design the agent topology.
   - Use one maker for low-risk work.
   - Add a checker when the loop writes code, publishes content, spends money, changes data, contacts users, or could compound errors while unattended.
   - Add worktree isolation for parallel code changes.
   - Add connectors only for tools the loop must actually touch.

4. Generate the blueprint.
   - For a short request, answer inline.
   - If the user asks for a file, reusable template, automation spec, or implementation artifact, use `scripts/create_loop_blueprint.py`.
   - For detailed or high-risk loops, read `references/loop-design-reference.md` first.

5. Include verification and rollout.
   - Start with manual runs.
   - Then run on a low cadence or dry-run mode.
   - Only automate after the checker and stop condition have caught realistic failures.

## Required Output

Every loop design must include:

- Loop name and goal.
- Fit decision: why this task should or should not be looped.
- Trigger and cadence.
- State/memory location.
- Inputs and outputs.
- Maker instructions.
- Checker instructions or reason no checker is needed.
- Stop condition.
- Retry limit and escalation path.
- Tools/connectors/worktree isolation.
- Cost and risk controls.
- First-run checklist.

## Quality Bar

Do not design a vague loop. If the done condition is subjective, convert it into a review checklist or require human approval.

Do not let the maker grade itself for consequential work. Use a checker with different instructions.

Do not hide human responsibility. A loop can reduce prompting, but the user still owns verification, cost, and product judgment.

## Script

Use the script to create a scaffolded markdown blueprint:

```bash
python3 .codex/skills/loop-engineering-generator/scripts/create_loop_blueprint.py \
  --project "Example Project" \
  --task "Triage failed CI every morning" \
  --output loops/ci-triage-loop.md
```

Optional arguments: `--trigger`, `--cadence`, `--state-file`, `--owner`, `--risk`, `--max-retries`, `--connector`, and `--worktree`.

After generating the scaffold, fill in concrete project paths, commands, schemas, and acceptance checks from the user's repo or stated environment.

## Reference

Read `references/loop-design-reference.md` when:

- The user wants a general-purpose generator output.
- The loop spans multiple agents, tools, or systems.
- The loop is intended to run unattended.
- The task is about coding, publishing, payments, user data, or production operations.
