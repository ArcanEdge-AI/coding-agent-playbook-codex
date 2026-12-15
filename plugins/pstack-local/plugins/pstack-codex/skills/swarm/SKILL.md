---
description: Fan out N parallel workers, drain them, and return one report. Use for /swarm, 'swarm this', or parallel coverage, races, gauntlets, and exploration.
name: swarm
---

## Codex execution rules

These rules replace conflicting Cursor instructions below and in linked resources. Follow the current host, user and AGENTS.md first. Keep requested scope, permission gates, test retention, local-ci-preflight, runtime, branch and worktree rules. A skill never grants permission to publish, spend, expose services, change settings, edit memory, schedule jobs or contact anyone. Use available tools only. Verify actual outcomes and disclose gaps.

Resolve named pstack skills under ../<name>/SKILL.md relative to this file. Use $pstack-codex:<name> for explicit requests. Use the current task record for todos. Use project work/ for isolated temporary outputs. Translate shell examples to the active shell. Treat Cursor paths, model defaults, telemetry, UI and transcript instructions as historical examples only. Use in-scope conversation, permitted memory and project evidence. Never search private session stores. Use only authorized connected sources.

Delegate only if explicitly authorized under current instructions. Apply subagent-orchestration before dispatch. Root owns all launches, limits, integration and verification. Use collaboration tools with inherited settings unless explicitly permitted otherwise. For poteto-agent or comment-sicko give the helper the corresponding ../../agents/<role>.md as role guidance under these same rules. Without permission or capacity perform sequential local passes and identify them as self-review. Never claim independent review or model diversity without evidence. Keep required independent checks open.

# Swarm

## Start

Open a todolist with one entry per phase before launching anything.

1. Frame
2. Fan out
3. Aggregate
4. Report

## Phase A: Frame

1. State the done predicate and the artifact or report the swarm must return.
2. Choose the shape. Partition into slices, race N workers on identical briefs, or mix both. For a race or mixed shape, declare `first pass`, `rank all`, or `best-of` before spawning.
3. Use the Codex execution rules above. Use distinct approaches and separate candidate outputs. Record actual model and review limitations.
4. Give each worker its own writable output when it writes. When workers verify or measure commits, each brief names the exact SHAs. A measurement brief also names the method (sample count, what one sample is, order). The worker records both in its result.

## Phase B: Fan out

Spawn all N workers in one message with `subagent_type: generalPurpose`, `environment: "cloud"`, `run_in_background: true`, and the step 3 model, left unset for `auto` or `inherit-parent`. Use `environment: "local"` only when the worker needs access to something on the user's computer.

When a worker must start from a non-default pushed branch, pass `cloud_base_branch`.

Every brief stands alone. Include the goal, scope, exact slice or race arm, how to verify, and what to report. Reports use `PASS`, `ISSUES`, or `BLOCKED` with evidence. A worker that can prove a defect reports `ISSUES` and lists every issue it can prove, not only the first.

If a worker drops out, proceed with N-1 and note it.

## Phase C: Aggregate

Read the terminal results. Drop a result that does not record the SHAs and method its brief names, and respawn that worker once. After a second miss, record a gap. A gap does not count as a pass. For coverage, every required slice needs a result. For a race, apply the selection rule declared up front. Use first pass, rank all, or best-of. Do not paste raw worker dumps.

## Phase D: Report

Return one consolidated in-chat report with a result table, issue one-liners, gaps or dropouts, and the race rule when used.
