---
description: Spawn N parallel candidates at the same task, pick a base, graft the strongest parts of the losers into it. Use for /arena, 'arena this', 'throw it in the arena', or when one attempt at a non-trivial artifact would lock in the wrong shape.
name: arena
---

## Codex execution rules

These rules replace conflicting Cursor instructions below and in linked resources. Follow the current host, user and AGENTS.md first. Keep requested scope, permission gates, test retention, local-ci-preflight, runtime, branch and worktree rules. A skill never grants permission to publish, spend, expose services, change settings, edit memory, schedule jobs or contact anyone. Use available tools only. Verify actual outcomes and disclose gaps.

Resolve named pstack skills under ../<name>/SKILL.md relative to this file. Use $pstack-codex:<name> for explicit requests. Use the current task record for todos. Use project work/ for isolated temporary outputs. Translate shell examples to the active shell. Treat Cursor paths, model defaults, telemetry, UI and transcript instructions as historical examples only. Use in-scope conversation, permitted memory and project evidence. Never search private session stores. Use only authorized connected sources.

Delegate only if explicitly authorized under current instructions. Apply subagent-orchestration before dispatch. Root owns all launches, limits, integration and verification. Use collaboration tools with inherited settings unless explicitly permitted otherwise. For poteto-agent or comment-sicko give the helper the corresponding ../../agents/<role>.md as role guidance under these same rules. Without permission or capacity perform sequential local passes and identify them as self-review. Never claim independent review or model diversity without evidence. Keep required independent checks open.

# Arena

Open a todolist with one entry per phase (Frame, Fan out, Cross-judge, Pick, Graft, Verify) before launching anything.

## Phase A: Frame

Every candidate gets the same prompt, so the prompt is the contract.

1. State the artifact each candidate is producing.
2. Derive the rubric, 3-6 concrete gradeable criteria for what success looks like on *this* task. It is the picker's tool in Phase D. Candidates only see the task.
3. Use the Codex execution rules above. Use distinct approaches and separate candidate outputs. Record actual model and review limitations.
4. Give each candidate its own output location (use work/arena-<slug>/candidate-<n>/ by default), per the **separate-before-serializing-shared-state** principle skill.

## Phase B: Fan out

Spawn all N subagents in one message with `run_in_background: true`, each with the task, the path to the shared grounding, its own output path, and instructions to produce the artifact and a short rationale naming the alternatives it considered and what it rejected.

If a candidate produces no output, proceed with N-1 and note the dropout.

## Phase C: Cross-judge

After Phase B, use an authorized independent read-only judge if available. Score each labeled candidate against the rubric and recommend a base. Disclose any missing cross-vendor check.

## Phase D: Pick a base

Read every candidate end to end before picking. Score each against the rubric criterion by criterion, not on holistic feel, and compare with the cross-judge when Phase C ran one. Agreement on the base confirms the pick. Disagreement means one of you is biased or the rubric was ambiguous. Read both rationales before deciding.

Pick the base a future maintainer can extend most easily without breaking invariants. When two feel tied, prefer the cleaner boundary or smaller API, per the Laziness Protocol.

## Phase E: Graft

Walk each losing candidate once more for what is worth porting into the base, usually one or two things per candidate, not most of it. Fold each graft in by hand, per the **redesign-from-first-principles** principle skill, so the result stays coherent under one mental model. Don't paste mechanically.

If the candidates converge on one shape, that is strong agreement. Note it and ship the consensus shape. No graft is needed. If they wildly diverge, Phase A was under-specified. Reframe and re-run rather than averaging the divergence.

## Phase F: Verify

Verify the synthesized artifact like any other output, per the **prove-it-works** principle skill. If verification finds a problem the arena missed, either Phase A was wrong (re-frame and re-run) or a candidate caught it and you missed the graft (go back to Phase E). Don't paper over it.

## Outputs

One synthesized artifact, with a short synthesis note alongside naming the base and why, the cross-judge's verdict or that Phase C skipped the judge, each graft with its source candidate, what was rejected and why, any convergence or dropouts, and the verification result.
