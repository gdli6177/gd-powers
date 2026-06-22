#!/usr/bin/env python3
"""Generate a markdown blueprint for an agent loop."""

from __future__ import annotations

import argparse
from datetime import date
from pathlib import Path
from textwrap import dedent


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Create a scaffolded loop engineering blueprint."
    )
    parser.add_argument("--project", required=True, help="Project name.")
    parser.add_argument("--task", required=True, help="Task the loop should perform.")
    parser.add_argument("--output", help="Path to write. Prints to stdout if omitted.")
    parser.add_argument("--trigger", default="manual", help="manual, scheduled, event, or goal.")
    parser.add_argument("--cadence", default="on demand", help="Schedule or event cadence.")
    parser.add_argument("--state-file", default="loops/STATE.md", help="External memory path.")
    parser.add_argument("--owner", default="human owner", help="Human owner for escalation.")
    parser.add_argument(
        "--risk",
        default="medium",
        choices=["low", "medium", "high"],
        help="Risk level.",
    )
    parser.add_argument(
        "--max-retries",
        default="3",
        help="Total attempts before escalation.",
    )
    parser.add_argument(
        "--connector",
        action="append",
        default=[],
        help="Connector/tool the loop may use. Repeat for multiple.",
    )
    parser.add_argument(
        "--worktree",
        action="store_true",
        help="Include git worktree isolation.",
    )
    return parser.parse_args()


def checkbox(label: str) -> str:
    return f"- [ ] {label}"


def build_blueprint(args: argparse.Namespace) -> str:
    connectors = ", ".join(args.connector) if args.connector else "None yet; add only if required."
    isolation = (
        "Use a dedicated git worktree or branch for every maker run."
        if args.worktree
        else "No worktree by default; add one if the loop edits code or runs in parallel."
    )
    checker_required = (
        "Required. Risk warrants independent verification; the maker must not grade itself."
        if args.risk in {"medium", "high"}
        else "Optional. Add a checker if the loop writes externally or changes shared files."
    )

    return dedent(
        f"""\
        # {args.project}: Loop Blueprint

        Created: {date.today().isoformat()}

        ## Goal

        Design an agent loop for: {args.task}

        ## Fit Decision

        {checkbox("Confirm this task is repeated or expected to recur.")}
        {checkbox("Confirm the loop has stable inputs and reviewable outputs.")}
        {checkbox("Confirm failure can be bounded by retry, dry-run, staging, or human review.")}

        Decision: TODO - loop / do not loop / narrow scope first.

        ## Trigger

        - Type: {args.trigger}
        - Cadence: {args.cadence}
        - Start condition: TODO
        - Archive-no-op condition: TODO

        ## State And Memory

        - State file or system: `{args.state_file}`
        - Must record:
          - last run time
          - input items considered
          - work selected
          - decisions made
          - attempts and failures
          - next action
          - escalations

        ## Inputs

        - TODO: project files, issue queue, source directory, dashboard, API, or inbox.

        ## Outputs

        - TODO: report, diff, PR, ticket update, generated file, message, or dashboard row.

        ## Maker Agent

        Role: perform one bounded unit of work for `{args.task}`.

        Instructions:

        1. Read the project instructions and `{args.state_file}`.
        2. Select one eligible work item.
        3. Produce the expected artifact.
        4. Run the required checks.
        5. Update state with evidence, not just a summary.
        6. Stop after one unit of work.

        Forbidden actions:

        - TODO: destructive commands, production writes, payments, broad refactors, user contact.

        ## Checker Agent

        Checker policy: {checker_required}

        Pass only if:

        - TODO: objective acceptance criterion 1.
        - TODO: objective acceptance criterion 2.
        - TODO: required command or schema passes.
        - TODO: state was updated with evidence.

        Reject with:

        - failed criterion
        - exact evidence
        - repair instruction for the maker

        ## Stop Condition

        The loop is done only when:

        - TODO: machine-checkable condition.
        - TODO: no unresolved checker failures remain.
        - TODO: `{args.state_file}` records completion.

        ## Retry And Escalation

        - Max attempts: {args.max_retries}
        - Escalate to: {args.owner}
        - Escalate immediately for credentials, private data, destructive changes, unclear test failures, conflicting requirements, or budget overruns.

        ## Tools And Isolation

        - Connectors: {connectors}
        - Isolation: {isolation}
        - Tool allowlist: TODO
        - Tool denylist: TODO

        ## Cost Controls

        - Run frequency: {args.cadence}
        - Token/time budget: TODO
        - No-op behavior: archive or record a short no-op result without notifying the owner.
        - Use checker only where the second opinion is worth the cost.

        ## Risks

        - Verification risk: TODO
        - Comprehension debt risk: TODO
        - Over-automation risk: TODO
        - Connector/action risk: TODO

        ## First Manual Run

        {checkbox("Run the maker once manually.")}
        {checkbox("Run the checker independently.")}
        {checkbox("Confirm state is updated correctly.")}
        {checkbox("Confirm failures escalate instead of looping forever.")}
        {checkbox("Only then schedule or automate the loop.")}

        ## Automation Prompt

        ```text
        You are running the {args.project} loop for: {args.task}

        Read the project instructions and `{args.state_file}`. Pick one eligible work item.
        Perform one bounded maker step, run the required checks, update state with evidence,
        and stop. If the stop condition is satisfied, mark the loop complete. If requirements
        conflict, risk is too high, or attempts exceed {args.max_retries}, escalate to {args.owner}.
        ```
        """
    )


def main() -> None:
    args = parse_args()
    blueprint = build_blueprint(args)

    if args.output:
        output = Path(args.output)
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(blueprint, encoding="utf-8")
        print(f"Wrote {output}")
    else:
        print(blueprint)


if __name__ == "__main__":
    main()
