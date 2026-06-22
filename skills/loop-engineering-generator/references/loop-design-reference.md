# Loop Design Reference

## Concept

Loop engineering designs the system that prompts agents repeatedly, instead of relying on a human to type every next prompt. A good loop has an external state store, an explicit trigger, a maker, a verification path, and a stop or escalation condition.

Use this stack:

| Layer | Optimizes | Unit |
| --- | --- | --- |
| Prompt engineering | One instruction | One turn |
| Context engineering | What the model sees | One response |
| Loop engineering | When agents run, what they do, and how completion is verified | Many turns over time |

## Fit Filter

Good loop candidates:

- Repeated at least three times, or expected to recur.
- Has stable inputs and outputs.
- Has a reviewable artifact: file, diff, report, issue, ticket, message, PR, dashboard row.
- Can be checked by tests, schema, checklist, rubric, or separate reviewer.
- Failure can be bounded by retries, dry-run, staging, or human approval.

Bad loop candidates:

- One-off work.
- Open-ended strategy choices.
- Tasks with irreversible side effects and no approval gate.
- Work where the user cannot describe acceptable output.
- Loops that would create many actions faster than the user can review.

## Building Blocks

### Trigger

Choose one:

- Manual: user invokes the loop explicitly.
- Scheduled: cron, automation, or recurring task.
- Event-driven: new issue, failing CI, webhook, new file, RSS item, database change.
- Goal-driven: keep going until a verifiable condition is true.

### Memory

The model should not be the memory. Store state outside the chat:

- `loops/<name>/STATE.md`
- issue tracker labels and comments
- queue table
- Linear/Jira board
- git branch plus commit history

Minimum state fields:

- last run time
- current goal
- candidate work items
- decisions made
- attempts and failures
- next action
- blocked/escalated items

### Maker

The maker performs the work. Its prompt should include:

- role
- inputs
- allowed files/tools
- forbidden actions
- one unit of work per run
- expected artifact
- tests or checks to run
- state update requirement

### Checker

Use a checker when the loop has meaningful risk. Its prompt should include:

- acceptance criteria
- evidence to inspect
- commands or files to verify
- reasons to reject
- retry feedback format
- escalation threshold

Keep maker and checker separate. The agent that produced the artifact should not be the only judge of completion.

### Isolation

Use git worktrees or branches when multiple agents may edit code concurrently. Use dry-run mode for external systems. Use staging credentials for production-like tests.

### Connectors

Add connectors only when they remove manual glue:

- GitHub/GitLab for issues, PRs, CI.
- Linear/Jira for tickets.
- Slack/Feishu/email for notifications.
- Database/read APIs for monitoring.
- Browser/computer use for web workflows.

Every connector needs an allowlist of actions.

## Blueprint Template

```markdown
# <Loop Name>

## Goal

## Fit Decision

## Trigger

## State And Memory

## Inputs

## Outputs

## Maker Agent

## Checker Agent

## Stop Condition

## Retry And Escalation

## Tools And Isolation

## Cost Controls

## Risks

## First Manual Run

## Automation Prompt
```

## Stop Condition Patterns

Prefer objective checks:

- file exists at path
- schema validates
- tests pass
- lint/typecheck pass
- PR has required labels
- report contains required sections
- no unresolved checklist items remain

For subjective work, use a rubric:

```text
Pass only if:
- The output answers the requested question.
- Every strong claim cites a source.
- No forbidden action occurred.
- Ambiguous items are marked for human review.
```

## Retry Policy

Default:

- 1 initial attempt.
- 2 repair attempts with checker feedback.
- Escalate after 3 total failures.

Escalate immediately when:

- credentials, payments, or private data are involved
- the checker sees destructive changes
- tests fail for unclear reasons
- requirements conflict
- cost or runtime exceeds budget

## Rollout Ladder

1. Manual: run once and inspect every artifact.
2. Assisted: run from a command, still no external writes.
3. Dry-run scheduled: writes only to state/report files.
4. Gated automation: checker passes, human approves external actions.
5. Limited autopilot: low-risk actions only, with digest.
6. Full loop: unattended within explicit budgets and escalation rules.

## Common Failures

- No external memory, so every run starts from zero.
- Done condition is subjective.
- Maker checks its own output.
- Loop has tool access broader than its job.
- Loop runs more often than the user can review.
- The loop optimizes for activity rather than useful completed work.
- Human stops reading diffs and accumulates comprehension debt.
