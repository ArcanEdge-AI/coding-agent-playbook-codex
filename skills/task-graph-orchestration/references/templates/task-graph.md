# Task Graph: [Task Name]

Use only for formal planning. Keep small or linear work in the normal plan.

## Graph Metadata

- Goal: [One concrete outcome]
- Owner: [Main agent or coordinating task]
- Repository and workspace: [Current verified context]
- Applicable instructions: [Paths or sources]
- Status: [Proposed / Active / Blocked / Complete]
- Last updated: [Timestamp or execution checkpoint]
- Graph-mode reason: [Why this structure is justified]
- Multi-session preflight: [Not needed / completed with evidence / blocked]
- Helper-launch and retry allowance: [0 when no delegation is planned, otherwise finite count]
- Auxiliary-worktree budget: [Finite count; default 0]

## Success Criteria

- [Observable criterion]
- [Required validation]
- [Required user-visible result]

## Nodes

| ID | Bounded outcome | Inputs | Produced artifact or decision | Acceptance condition | Depends on | Reads | Writes or mutable state | Executor | Verification gate | Status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| N0 | [Work] | [Authoritative inputs] | [Output] | [Observable rule] | None | [Scope] | [Scope or None] | [Root or directly assigned helper] | [Evidence] | Ready |

Node states: Proposed, Ready, Running, Complete, Failed, Blocked, or Superseded.

## Dependency Edges

| From | To | Consumed artifact or decision |
| --- | --- | --- |
| N0 | N1 | [Why N1 cannot correctly begin without accepted N0 output] |

Do not add an edge solely to mirror list order.

## Hidden-Constraint Review

- Shared file writes: [None or exact conflicts]
- Shared mutable state: [Ports, services, environments, locks, credentials, rate limits, or cost]
- Schema, interface, migration, or contract ordering: [None or exact dependency]
- External task, branch, worktree, or pull-request ownership: [None or exact constraint]
- Approval-gated actions: [None or exact action and authority]

## Current Ready Set

- [Node IDs whose dependencies and hidden constraints are satisfied]

## Optional Helper Assignments

Remove this section when no helpers are used.

| Node | Helper role | Bounded benefit | Exact workspace and scope | Model / effort | Acceptance check | Attempt |
| --- | --- | --- | --- | --- | --- | --- |
| N0 | [Role] | [Independent evidence, parallel progress, or context reduction] | [Workspace and ownership] | [Verified profile or explicit settings] | [Evidence] | 1 |

Only root delegates. Helpers cannot delegate. Count retries against the allowance. Record failure and changed approach.

## Worktree Lifecycle

Worktrees do not imply delegation. Default to the current workspace. Only root issues permits and manages auxiliary worktrees.

| Worktree permit | Node or owner | Canonical path | Base ref and SHA | Branch or HEAD | Isolation reason | Integration target | Cleanup condition | State |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| W1 | [Owner] | [Exact path] | [Ref and SHA] | [Branch or detached SHA] | [Why sharing or serialization fails] | [Accepted handoff] | [Required evidence] | [proposed / active / removed / preserved] |

Remove the placeholder row when no auxiliary worktree exists.

## Execution Ledger

| Node | Attempt | Result | Evidence or produced artifact | Downstream nodes invalidated |
| --- | --- | --- | --- | --- |
| N0 | 1 | [Complete / Failed / Blocked] | [Path, command result, diff, or finding] | [None or IDs] |

## Completeness Check

- Expected node IDs: [IDs]
- Accepted node IDs: [IDs]
- Ready or running node IDs: [IDs or None]
- Missing node IDs: [IDs or None]
- Failed node IDs: [IDs or None]
- Blocked node IDs: [IDs or None]
- Superseded node IDs: [IDs or None]

## Blockers and Recovery

Use one row per unresolved obstacle. Refer to the execution ledger for completed work and verification evidence. Omit this section when clear.

| Affected nodes | Outstanding result | Obstacle | Recovery attempts and results | Condition to resume | First action after rechecking |
| --- | --- | --- | --- | --- | --- |
| [IDs] | [Unmet criterion] | [Exact constraint or gate ID] | [Ledger entries or reason none applies] | [Decision, authority, or observable change needed] | [Next action] |

## Approval Gates

| Gate | Action | Exact scope and consequence | Required authority | Status |
| --- | --- | --- | --- | --- |
| G1 | [Action] | [Target, audience, cost, permanence, and recovery path] | [User or system authority] | Blocked |

If no approval-gated action exists, write None and remove the placeholder row.

## Fan-In and Final Verification

- Consolidation nodes: [IDs and expected inputs]
- Integrated validation: [Commands, runtime checks, or inspection]
- Independent verification: [Independent source or reviewer and evidence, or reason not required; main-agent self-review does not satisfy an independent-review gate]
- Final diff reviewed: [Yes / No]
- Required nodes and gates complete: [Yes / No]
- Every task-created auxiliary worktree has a verified disposition: [Yes / No / N/A]
