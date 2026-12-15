---
description: Configure Benny and prepare its triage and repro automations. Use when installing Benny or changing its Slack, tracker, repository, routing, control, model, or budget settings.
name: setup-benny
---

## Codex execution rules

These rules replace conflicting Cursor instructions below and in linked resources. Follow the current host, user and AGENTS.md first. Keep requested scope, permission gates, test retention, local-ci-preflight, runtime, branch and worktree rules. A skill never grants permission to publish, spend, expose services, change settings, edit memory, schedule jobs or contact anyone. Use available tools only. Verify actual outcomes and disclose gaps.

Resolve named pstack skills under ../<name>/SKILL.md relative to this file. Use $pstack-codex:<name> for explicit requests. Use the current task record for todos. Use project work/ for isolated temporary outputs. Translate shell examples to the active shell. Treat Cursor paths, model defaults, telemetry, UI and transcript instructions as historical examples only. Use in-scope conversation, permitted memory and project evidence. Never search private session stores. Use only authorized connected sources.

Delegate only if explicitly authorized under current instructions. Apply subagent-orchestration before dispatch. Root owns all launches, limits, integration and verification. Use collaboration tools with inherited settings unless explicitly permitted otherwise. For poteto-agent or comment-sicko give the helper the corresponding ../../agents/<role>.md as role guidance under these same rules. Without permission or capacity perform sequential local passes and identify them as self-review. Never claim independent review or model diversity without evidence. Keep required independent checks open.

# Set up Benny for Codex

Confirm target repository, authorized issue sources and scope. Use the bundled ../../automations/benny/ templates and installed pstack-codex skills. Keep project configuration separate. Never install Cursor settings or commit credentials.

## 2. Adapt the configuration

Open these copied examples:

- `../../templates/configuration.example.yaml`
- `../reproduce-and-fix-issues/references/feature-map.example.md`

Create user-owned copies outside `../../automations/benny/`. These are configuration files, not pack files. Example locations:

- Project config, such as `.agents/benny/configuration.yaml`
- Project feature map, such as `.agents/benny/feature-map.md`
- Project routing map, such as `.agents/benny/routing.md`
- User config, such as `~/.config/benny/configuration.yaml`
- User feature map, such as `~/.config/benny/feature-map.md`

Fill one feature-map section for every user-facing feature the automation may reproduce. Keep it at the user point of view. Do not freeze implementation details or current code paths in the map.

Do not edit the copied examples. Pack refreshes may update source-managed files after conflict review, but they must never touch the user-owned copies.

Prefer committed, secret-free files in the target repository when a fresh automation checkout must read them. Otherwise paraphrase the required values into the live prompt. Reference a repository file only after the built-in `/automate` skill confirms that the file is committed in the repository where the automation runs.

Use stable repository-relative paths for committed pack and configuration files. Never reference the plugin source directory or a plugin cache path from a live automation.

## 3. Fill the required choices

Ask for or confirm:

- Source Slack channel ID
- Optional operations or status channel ID
- Repository URL and default branch
- Triage identity or Slack user ID
- Issue tracker type, team, project, labels, and intake status
- Tracker adapter skill or MCP actions
- Optional routing map path
- Required control skill name
- Required user-facing feature-map path
- Status emoji strings
- Pull request URL format
- Polling and effort budgets
- Model slug for triage, repro, code work, and media review

Use only model slugs shown as available in the user's Cursor model picker or supported model list. Do not guess a slug and do not carry over a private default.

The source channel, triage identity, repository, tracker adapter, control skill, and feature map must be explicit. Fail setup if any required value stays ambiguous.

Use pstack's `unslop` skill on the final automation names, descriptions, and prompt shims before saving them.

## 4. Check integration capabilities

The triage automation needs:

- Read access to the configured source Slack channel and its threads
- Thread-reply access in that channel
- Attachment metadata and file download access when reports include media
- Search, read, create, and update access through the configured issue-tracker adapter

The repro automation needs:

- Read access to the source thread
- Thread-reply access in the source channel
- Optional post and edit access in the configured operations channel
- Repository read and history access
- A pull request action that can open a draft pull request
- The configured control-adapter skill

Prefer configured Cursor Slack actions for reads and posts. The optional `BENNY_SLACK_BOT_TOKEN` may fill a narrow gap such as editing one operations status message or downloading an attachment. Store the value in a secret manager or environment, not in YAML.

Do not use undocumented integration endpoints.

## 5. Prepare the routing map

If the user wants reroutes or owner pings:

1. Copy `../triage-issue-reports/references/routing.example.md` outside `../../automations/benny/`.
2. Replace every placeholder with public or organization-local values.
3. Keep owner pings off by default.
4. Allow a ping only for a configured feature owner or a confirmed likely regression author.

If no routing map is configured, triage may classify a report but must not guess a destination or owner.

## 6. Verify the control adapter

Read `../reproduce-and-fix-issues/references/control-adapter.md` and the user's completed feature map.

Confirm that the named skill can:

- Bring up the target app
- Navigate every mapped feature through the real UI
- Exercise mapped states through declared adapter actions
- Inspect state without forcing the result
- Capture screenshots
- Start and stop a recording
- Clean up its processes and temporary data

If any capability is missing, leave the repro automation disabled. It must fail closed rather than claim a reproduction it did not perform.

## 7. Prepare the live automations

Prepare separate triage and reproduction prompts from the bundled templates. Reference the installed skills by qualified Codex name, the project configuration and exact working directory. Confirm integrations and access in the intended runtime. Default to draft-only reporting. Check existing automations for duplicates. Only create or update explicitly requested schedules via automation_update and verify the returned configuration. Do not post, push or change issue status without explicit scope.

## 8. Test thread safety

Use a test channel or a harmless test report.

Before testing, confirm that the target repository's `.cursor/settings.json`, `../../automations/benny/`, and every referenced secret-free configuration file are committed on the branch used by the automation checkout. Confirm that both live prompts point at their exact committed operational files. If any check fails, stop. Tell the user that the automation cannot be enabled yet.

Verify:

1. Triage stores the root `thread_ts` and posts exactly one verdict as a reply.
2. The verdict contains one configured marker.
3. Repro accepts the marker only from the configured triage identity.
4. Repro keeps the same immutable source coordinates.
5. No source-channel root message appears.
6. A delegated worker cannot use any Slack write action.
7. Missing coordinates, a deleted parent, or a failed preflight produces no post and no tracker issue.

Enable normal traffic only after all seven checks pass.
