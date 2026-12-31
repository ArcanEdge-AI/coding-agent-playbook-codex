---
name: task-graph-orchestration
description: Plan work whose handoffs, conflicting writes, approval gates, or verification dependencies affect what can proceed or must be rechecked. Keep linear work lightweight, including mechanical changes across many files.
---

# Task Graph Orchestration

Record bounded outcomes and real dependencies. Nodes represent outcomes. Avoid new graph infrastructure.

## Decide Whether to Use a Formal Graph

Use a formal graph when handoffs, conflicting writes, layered consolidation, or separate verification and approval gates affect what can proceed or which work a failure invalidates. File count alone is insufficient. A two-file migration can need a graph if the rollout order matters.

Skip formal graph mode when the task is small, genuinely linear, dominated by one coherent design judgment, limited to tightly coupled writes, or cheaper to execute than to maintain as a graph. Skipping graph mode does not waive relevant skills or verification, and graph mode does not require delegation.

## Establish the Preflight

1. Inspect the request, repository state, applicable instructions, validation surfaces, and existing ownership.
2. Use the multi-session-coordination skill first when related tasks, branches, worktrees, pull requests, or active-work records may affect ownership or contracts.
3. Define the overall goal and observable success criteria.
4. Identify actions requiring explicit approval because they are audience-facing, destructive, irreversible, sensitive, production-impacting, materially costly, or outside existing authority.
5. Read references/templates/task-graph.md before creating a formal graph artifact.
6. Use the worktree-lifecycle skill when any node proposes or owns an auxiliary worktree.

Keep a medium graph in the working plan or response. For long-running, multi-phase, or multi-session implementation, create .codex/task-graphs/<task-slug>.md only when repository policy permits that local coordination artifact. Do not create a repository artifact for an informational question or when the task does not authorize changes.

## Define the Graph

Define each meaningful node with:

- a stable identifier
- one bounded goal
- required inputs and authoritative sources
- the produced artifact or decision
- an observable acceptance condition
- only the upstream nodes whose accepted output it consumes
- read scope and write or mutable-state ownership
- an executor: root by default, or one directly assigned helper when delegation has a concrete benefit
- a verification gate proportionate to risk
- a current state
- an exact workspace, plus a root-issued worktree permit only when an auxiliary checkout is justified

Use states consistently: Proposed, Ready, Running, Complete, Failed, Blocked, or Superseded.

Audit every proposed edge:

> Can the downstream node correctly begin without consuming an accepted output or decision from the upstream node?

If yes, do not add a dependency merely to preserve narrative order. Track overlapping writes, shared mutable state, schema or interface ordering, external ownership, resource limits, and approval gates as hidden constraints.

Add a consolidation node when several accepted outputs must be combined. Add independent verification when required by the risk or affected scope. Identify the chain of required outcomes that controls completion and the work that is ready now.

## Execute Ready Work

Execute only nodes whose dependencies and hidden constraints are satisfied. After each result, update the existing record and continue with newly ready work. A blocked node holds only the work that depends on it. Keep the overall task active while independent work can proceed.

The main agent completes coherent work directly by default. Use helpers sparingly, only when independent evidence, parallel progress, or context reduction justifies the coordination and review overhead, or governing instructions require independent assistance:

- use a direct root-to-helper assignment
- apply the subagent-orchestration skill and its assignment contract
- set a finite helper-launch and retry allowance
- assign disjoint ownership or serialize conflicting writes
- select and establish the approved task-based model and reasoning effort
- require the helper to execute directly without spawning descendants
- verify the returned artifact before accepting it

Graph planning does not authorize helpers, worktrees, spending, or broader permissions. A graph may contain many nodes and use no helpers. Runtime capacity is a constraint, not a reason to queue speculative work.

## Verify and Retry Selectively

Validate each necessary handoff and the final combined result. When a gate fails:

- preserve accepted outputs whose inputs remain valid
- keep independent work moving and try a different authorized method if the chosen method caused the failure
- preserve the agreed outcome and acceptance criteria and obtain approval before substituting a different result
- repeat downstream work only when its consumed input changed
- update the affected graph portion when the failure reveals a missing dependency
- stop unchanged retries when evidence shows the approach is not progressing

Retries and replacements remain within the finite helper allowance when delegated. Expand execution cost only for an identified new dependency, invalidated gate, or changed user scope; obtain user approval immediately before a material expansion.

Use the graph to inform progress updates. Surface changes to the expected result, dependencies, timing, or decisions the user can still influence. Keep routine node transitions in the task record.

## Recover and Resume

For each unresolved blocker, link the affected nodes to the evidence and recovery attempts. Record the condition that would unblock them and the first action to take once it holds. On resumption, recheck that condition, ownership, inputs, and authority before using prior results.

Before completion, reconcile the requested outcomes with node states, required approval gates, helper assignments, and every task-created auxiliary worktree. Continue any outstanding work that can proceed. Report blockers as they arise. Stop at a blocker only when no authorized work can advance the remaining outcomes. Honor explicit pause points.

## Enforce Approval Gates

Complete safe inspection, reversible preparation, and validation before a gate when useful. Check whether an explicit request or still-valid approval covers the exact target, scope, consequences, audience, and material cost. Ask at the gated action if authority is missing or a binding rule calls for a separate confirmation. Keep independent work moving. Any expansion requires authority for the new scope.

## Respect Instruction-Only Limits

The plan provides no mechanical enforcement. Recheck repository state, ownership, inputs and approvals at consequential transitions.
