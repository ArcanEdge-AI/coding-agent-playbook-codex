---
description: 'Apply before you measure, and before you trust, report, or act on a number you measured: a speedup, a regression, a throughput, a latency, or an eval result. Find what limits it, and rule out that it measured something other than the work you think.'
name: principle-explain-the-number
---

## Codex execution rules

These rules replace conflicting Cursor instructions below and in linked resources. Follow the current host, user and AGENTS.md first. Keep requested scope, permission gates, test retention, local-ci-preflight, runtime, branch and worktree rules. A skill never grants permission to publish, spend, expose services, change settings, edit memory, schedule jobs or contact anyone. Use available tools only. Verify actual outcomes and disclose gaps.

Resolve named pstack skills under ../<name>/SKILL.md relative to this file. Use $pstack-codex:<name> for explicit requests. Use the current task record for todos. Use project work/ for isolated temporary outputs. Translate shell examples to the active shell. Treat Cursor paths, model defaults, telemetry, UI and transcript instructions as historical examples only. Use in-scope conversation, permitted memory and project evidence. Never search private session stores. Use only authorized connected sources.

Delegate only if explicitly authorized under current instructions. Apply subagent-orchestration before dispatch. Root owns all launches, limits, integration and verification. Use collaboration tools with inherited settings unless explicitly permitted otherwise. For poteto-agent or comment-sicko give the helper the corresponding ../../agents/<role>.md as role guidance under these same rules. Without permission or capacity perform sequential local passes and identify them as self-review. Never claim independent review or model diversity without evidence. Keep required independent checks open.

# Explain the Number

- **Write the decision before you run.** Name the result that would change it, and the noise floor. Stop when the run-to-run spread is larger than the effect.
- **Ask "why not double?"** Name the resource or code path that bounds the result, from a profile or counters taken during a run. A guess from reading the code is not a limiter.
- **List what else the number could be measuring** (errors, skipped or cached work, code that never ran, an untuned side, noise, a piece too small to matter) and rule out each one with evidence.
- **Keep the run count, the spread, and the limiter with the number.**

For a performance number, run the [benchmark-checklist](../benchmark-checklist/SKILL.md) skill. For an eval result, ask whether every run did the task, whether the gap holds across trials and models, and whether the scenario matters.
