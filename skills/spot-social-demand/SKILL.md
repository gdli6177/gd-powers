---
name: spot-social-demand
description: Inspect an X/Twitter or Reddit post, thread, comment set, screenshot, or pasted social-media text for evidence of a latent user need. Use when the user wants to look through a post, decide whether a complaint or request signals real demand, reconstruct the person's task and obstacle, or choose whether to save, investigate, or ignore a possible opportunity. Focus on single posts or user-supplied batches, not broad autonomous market searches.
---

# Spot Social Demand

## Core Principle

Treat a post as evidence, not as a market.

Reconstruct this chain:

```text
person -> situation -> goal -> task -> obstacle -> cost
       -> current workaround -> unmet need
```

Do not force every complaint, feature request, or popular post into a demand
hypothesis. Prefer an honest "weak signal" over an imaginative product idea.

## Get the Source

- For a URL, use an available platform or web-reading tool to retrieve the post.
  Include the surrounding thread and relevant comments when accessible.
- For pasted text, analyze only the supplied material.
- For a screenshot, distinguish visible text from inferred context.
- If a URL cannot be read, ask for the post text, comments, or a screenshot. Do
  not guess what the inaccessible post says.
- Preserve the source URL when one is supplied.

Read [references/demand-signals.md](references/demand-signals.md) when the
signal is ambiguous, the post is mostly emotional, or comments materially
change the interpretation.

## Analysis Workflow

### 1. Separate observation from inference

Record:

- **Observed**: what the author explicitly says or demonstrably does
- **Inferred**: the likely person, situation, task, obstacle, or cost
- **Unknown**: facts required before treating the signal as validated

Quote or closely paraphrase only the minimum source language needed. Never
present an inferred occupation, motive, frequency, or willingness to pay as a
fact.

### 2. Reconstruct the demand chain

Identify:

1. **Person**: Who appears to have the problem? Distinguish the user from a
   buyer or from someone describing another person's problem.
2. **Situation**: What event, workflow, or context activates the problem?
3. **Goal**: What outcome is the person trying to reach?
4. **Task**: What are they trying to do? Classify it as functional, emotional,
   or identity/social. Treat identity/social as a subtype of emotional when a
   two-part classification is more useful.
5. **Obstacle**: What blocks or degrades the task?
6. **Cost**: What time, money, repeated effort, risk, missed opportunity, or
   emotional burden results?
7. **Current response**: What tool, manual process, workaround, avoidance, or
   help-seeking behavior do they use?
8. **Gap**: Why does the current response remain inadequate?

Do not invent missing links. Mark them unknown.

### 3. Judge the evidence

Use three labels:

- **Strong demand signal**: A concrete task and obstacle are visible, the
  obstacle has meaningful cost or stakes, and the person shows solution-seeking
  behavior, repeated exposure, or an inadequate workaround.
- **Possible demand signal**: The task and obstacle are plausible, but cost,
  recurrence, current behavior, or the solution gap remains unclear.
- **Weak or unusable signal**: The post is mainly opinion, entertainment,
  generic frustration, hypothetical interest, promotion, or a feature request
  with no recoverable task and obstacle.

Explain the label from evidence. Do not use likes, upvotes, or impressions as
proof of demand. Replies may provide corroboration, but one thread is still a
selected sample rather than market validation.

### 4. State the hypothesis

Use this form only where the evidence supports it:

> When [person] is in [situation], they need to [task] so they can [goal], but
> [obstacle] causes [cost]. They currently [response], which falls short
> because [gap]. This suggests a possible need for [desired progress], not
> necessarily a particular product feature.

Describe the needed progress before proposing a solution. Do not turn the
analysis into a startup idea list unless the user asks.

### 5. Recommend the next move

Choose one:

- **Save and corroborate**: Search later for independent people with the same
  task and obstacle.
- **Ask to clarify**: Suggest one neutral question that exposes frequency,
  consequence, workaround, or dissatisfaction without pitching.
- **Ignore for now**: Explain which essential evidence is absent.

Do not draft outreach or a sales reply unless the user asks. Use
`write-helpful-first-outreach` for that later stage when available.

## Output Format

Keep the answer compact enough to use while browsing.

```markdown
# Demand Signal

**Verdict:** Strong / Possible / Weak
**Source:** URL, if supplied

## What is actually visible
- Observed:
- Inferred:
- Unknown:

## Demand chain
- Person:
- Situation:
- Goal:
- Task:
- Task type:
- Obstacle:
- Cost or stakes:
- Current response:
- Remaining gap:

## Demand hypothesis
[One evidence-bounded statement]

## Why this may be wrong
[The strongest alternative explanation or missing evidence]

## Next move
Save and corroborate / Ask to clarify / Ignore for now
[One concrete next step or neutral question]
```

For multiple user-supplied posts, analyze each independently first. Then, only
if requested, group posts that share the same person, situation, task, and
obstacle. Do not cluster them merely because they use the same keywords.
