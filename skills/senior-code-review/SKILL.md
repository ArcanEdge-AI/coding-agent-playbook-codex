---
name: senior-code-review
description: Use before finalizing a meaningful code change. Reviews the final diff for correctness, scope control, maintainability, validation gaps, safety risk, performance risk, accessibility risk, and subagent claims that still need verification.
---

# Senior Code Review Skill

Review the final diff. Keep required gates and relevant checks.

For disputed findings, check the requirement and reproduce when feasible. Retain, revise or withdraw each with evidence. State remaining uncertainty.

## Scope and ownership

- unrelated changes
- accidental formatting churn
- generated, vendored, compiled, or package-owned files
- unused imports, variables, types, functions, or files caused by the change
- behavior changes beyond the request

## Design and maintainability

- naming clarity
- consistency with existing patterns
- incomplete fixes that minimize the diff while leaving required behavior unresolved
- abstractions without a demonstrated boundary, invariant, meaningful duplication, or variability
- substantial flow replacements without evidence of a significant benefit over improving the existing implementation, accounting for migration, verification, and maintenance costs
- unnecessary change amplification across unrelated components
- speculative configurability
- material technical debt without its scope, rationale, and follow-up condition

### Code comments

Classify comments added, removed, or affected by the diff by their purpose.

- **Redundant.** Remove comments that repeat clear code.
- **Stale.** Verify the current behavior, then correct or remove the comment.
- **Shortcut.** Inspect the underlying compromise. Fix it within scope or record its impact and a concrete follow-up before removing the comment.
- **Rationale.** Preserve concise inline explanations of constraints a future edit could break, including compatibility workarounds and invariants. Record significant architectural decisions in the project's decision docs and leave a one-line pointer beside the code that states the constraint.
- **Required.** Preserve tool directives, required public documentation, and license notices.

If a comment's purpose is unclear, check the surrounding code, tests, or history before removing it.

When a new temporary workaround must ship, reuse an existing issue or open one in the project's issue tracker when authorized. Record the affected behavior, why the workaround is needed, the intended fix, and the condition for removing it. Link the issue in the change summary and beside the code if a future editor needs it. If filing is unavailable or unauthorized, include a ready-to-file issue in the handoff.

## Behavior and affected risks

- API compatibility required by supported consumers or explicit commitments
- legacy paths or fallbacks retained without demonstrated dependencies, or removed despite unresolved consumers
- support commitments invented for hypothetical users, obsolete test accounts, fixtures, or intermediate development versions
- code retirement that discards useful data without authority or weakens necessary correctness safeguards
- migration risk
- safety risk
- performance risk
- accessibility regressions

## Validation

- missing or weak evidence for the complete affected behavior
- redundant tests, fixtures, or mocks, or tests preserving abandoned fixes or implementation details instead of required behavior
- proposed cases without a credible wrong result the remaining checks would miss, or focused tests outside an explicit repository exception for a named rule impractical to cover at a supported entry point
- optional harness retries after one evidence-based setup correction fails, production changes made solely to satisfy a mock, or removal of temporary tests before their required assertions have passing coverage

## Delegation and worktrees, when used

- subagent claims that were not independently verified
- helper launches or retries that exceeded the recorded finite allowance or were not reconciled
- unnecessary helper use whose concrete benefit does not justify context, coordination, and review overhead
- child runtime that differs from the authorized per-task selection or applicable default, unverifiable settings, or permissions, scope, authority, or workspace expansion beyond the parent assignment
- progress or task-reporting messages that set `model`, `reasoning_effort`, `thinking`, or analogous destination-setting overrides, or altered a parent or peer task
- task-created auxiliary worktrees without integration evidence and a verified `removed` or exact-blocker `preserved` disposition

## Acceptance and report

Check each material finding against the request and the affected behavior. Inspect the final diff when available.

- For authorized changes, fix confirmed issues within scope. Verify that the original failure is resolved and rerun affected checks. Keep the finding open until the evidence supports closure.
- For a finding you reject, explain which requirement or evidence rules it out.
- For review-only work, report confirmed findings and their impact without editing. For blocked or out-of-scope corrections, state the remaining risk and the next action. Keep unmet acceptance gates open.

Use the existing review record or final response. Before recommending approval, confirm that any required independent review still covers the corrected result.

Ask:

```text
Would I approve this in code review?
```

Before recommending any test code, including a temporary harness, ask which specific wrong outcome the existing checks and direct observation would miss. Consider the effort to write, debug, and maintain the check. Flag redundant work and consequential gaps separately. Prefer an existing E2E flow. A sufficient existing check can justify zero new tests. Investigate failures against the supported contract. Keep required assertions and repository gates, preserve user-owned tests, and remove only task-created diagnostics and their exclusive support after required coverage passes.

Follow the requested review format and any required project fields. Lead with actionable findings in severity order, with locations, consequences, evidence, and recommended corrections. If there are none, say so and identify material gaps. For a self-review, incorporate the result into the task response.

Use this template when it helps summarize implementation work. Omit unused sections.

```text
Summary:
- Changed X to do Y.

Verification:
- Ran: [command or check]
- Result: [passed/failed/not run, with reason]

Notes:
- [Assumptions, unrelated issues, subagent usage, follow-ups, or risk notes if any]
```
