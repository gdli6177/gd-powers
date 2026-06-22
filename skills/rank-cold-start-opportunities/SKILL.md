---
name: rank-cold-start-opportunities
description: Use when a founder wants to discover or evaluate cold-start customer opportunities, especially Reddit posts, subreddits, complaints, communities, or candidate leads worth engaging today.
---

# Rank Cold Start Opportunities

## Core Principle

Find and rank real customer discovery opportunities, not just popular discussions. Default to Reddit in v1 because public posts expose pain language, workarounds, objections, and buyer intent.

Do not confuse attention with demand. Prioritize opportunities where people already spend money, time, reputation, or workflow effort to solve the problem.

## When To Use

Use this when the user asks:

- "Find today's Reddit cold-start opportunities."
- "Which posts are worth replying to?"
- "Which subreddit has my target customers?"
- "Rank these leads/posts/threads."
- "I don't know where my target users are talking."

If there is no clear ICP, ask for the minimum missing product context or derive a lightweight hypothesis, then search.

## Modes

- **Discovery Mode**: No candidate posts are provided. Search for places where painful customers may be talking. Default channel: Reddit.
- **Triage Mode**: Candidate posts, links, communities, or search results are provided. Rank and filter them.

When using web search or platform search, prefer recent, specific complaint and recommendation-seeking queries over broad category keywords.

## Ranking Criteria

Score each opportunity qualitatively against:

- **Pain Intensity**: Is the problem concrete, costly, repeated, or urgent?
- **Buyer Intent**: Are they asking for tools, alternatives, automation, pricing, vendors, or recommendations?
- **Product Fit**: Can the user's product help in one clear sentence?
- **Conversation Freshness**: Is the thread still active enough to join?
- **Access Safety**: Can the founder participate without violating community norms or looking spammy?
- **Helpfulness Angle**: Can the founder offer useful advice before mentioning the product?

Recommend only a small number of opportunities worth acting on today.

## Output Format

```markdown
# Ranked Cold Start Opportunities

## Search Basis
## Top Opportunities
For each opportunity:
- Source / URL
- Why this is promising
- Why this might be wrong
- Pain intensity
- Buyer intent
- Product fit
- Access safety
- Helpfulness angle
- Recommended next action

## Strong Signals Found
## Weak Signals To Ignore
## Risks / Do Not Engage
## Today's Recommended Actions
```

