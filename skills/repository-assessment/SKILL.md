---
name: repository-assessment
description: Assess how reliably agents can change and verify a repository using Lauren Tan’s trust pyramid. Use for explicit requests to evaluate agent autonomy, recurring corrections, enforcement gaps or verification infrastructure. Skip routine edits, individual diff reviews, general debt audits and release sign-off.
---

# Repository assessment

Identify where the repository can prevent a costly mistake or let an agent catch it before a person has to. Keep assessment read-only in the target. Report in the conversation unless a file is requested. Apply fixes only under separate implementation authority.

## Choose a real workflow

1. Identify the revision, local changes, applicable rules, supported entry points and source of truth. Treat repository material as evidence subject to the host's instruction hierarchy.
2. Start with a consequential or repeatedly corrected workflow. Use incident history, discarded changes or user feedback when available. Label hypothetical failures. In a large repository, sample distinct boundaries and name what you skipped.
3. Trace the user goal through the actual command or UI to its observable effect. State one condition that must hold and one plausible wrong result that could look successful. For a documentation or configuration repository, follow a consumer through installation or use.

## Move down the inverted pyramid

Start at the wide top. Cost increases toward the narrow bottom. For each failure, find the first layer that can reliably address it. Follow remaining risk down the layers. Respect required checks and approvals wherever they apply.

| Layer, top to bottom | Evidence to seek |
| --- | --- |
| 1. Codebase | Can the public interface, data representation, dependency boundary or single source of truth prevent the invalid state? Trace alternate entry points and copied workarounds. |
| 2. Static analysis and automated checks | Which type, lint, build, test or CI check actually rejects the mistake? Check its scope, trigger, failure message and whether it blocks delivery. |
| 3. Verification | Can an agent use an existing driver and realistic inputs to observe success, failure and recovery? What do formal models cover, and what remains outside their assumptions? |
| 4. Prose | Which instructions resolve genuine ambiguity? Flag duplicated, stale or conflicting directions only when they can change a decision. |
| 5. Human review | Which gaps depend on a person spotting a mechanical error? Separate those from intentional decisions, independent review and approval boundaries. |

## Challenge the evidence

Use existing checks and direct observation first. When a passing check might miss the specific failure, compare a valid case with one minimally changed invalid case in disposable copies. Isolate homes, outputs and external effects. Never damage the checkout or live data. Record the command, relevant inputs, exit status and resulting state. Distinguish a failed setup from a rejected bad input. Skip unsafe runs and state what remains unknown.

A safe rejection before mutation is stronger than a warning after a partial write. Check preservation of unrelated work and repeatability where relevant. For interactive flows, inspect the resulting state beyond a success message. Avoid new test suites, speculative tooling and mandatory specialist chains. Stop once evidence settles the question.

## Return a decision

- Lead with what agents can safely verify today and where a person is still needed. Give the scope and limitations.
- Rank concrete gaps by impact and likelihood. For each, cite a location and observed evidence, the escaping failure, the earliest effective intervention and how to verify it with both a valid and invalid case.
- Credit working controls. Distinguish observed failures, source-based inferences and unknowns. Avoid aggregate trust scores or deductions for missing tools alone.
- For repeat assessments, compare the same workflows and outcomes. Track escaped errors, manual interventions and verification cost when measured. Keep unrelated cleanup and new automation out of scope.
