# Project hooks

Use this procedure when the user requests a hook or a recurring correction shows that a specific tool action needs early interception. Use an API, lint, type check, or supported runtime test for rules about the resulting code or behavior. When a confirmed bad pattern is already present, clean up in-scope examples the next agent could copy.

1. Identify the exact action to reject, a legitimate action that must still work, and the state that proves each outcome. If the rule is ambiguous, use feedback or an existing review check until it can reliably distinguish both cases.
2. Inspect the active project hook configuration and supported [Codex hook events and tool paths](https://learn.chatgpt.com/docs/hooks). Reuse the existing definition format. Append a new handler only when needed, preserving unrelated hooks and their order. Use a synchronous `PreToolUse` handler for a decision before a supported action runs. Make its denial explain the approved alternative.
3. Keep the handler within the target repository and match only the tool paths needed by the rule. Use the repository's available runtime and resolve scripts from the Git root so hooks also work in subdirectories. Inspect the handler and definition before asking the user to review and trust the exact hook in desktop **Settings → Hooks** or CLI `/hooks`.
4. Exercise the rejected action and the legitimate alternative through Codex. Confirm the hook caused the rejection and check the resulting state. Repeating setup should reuse the same handler. Report the exact paths, what was exercised, and any pending trust or runtime verification. Keep project checks and host permissions in place for requirements that need enforcement across tool paths.

## Git staging pilot

Use this example in a disposable Git repository or when the user wants this rule for a project. It denies direct `git add -A` and `git add --all` calls without paths. Scope it to those standalone commands. Shell scripts, compound commands, aliases, and other staging commands are outside this example's coverage.

- Copy [the example definition](../assets/git-staging/hooks.json) to `.codex/hooks.json`, or merge its handler into the project's existing hook configuration. Copy [the handler](../assets/git-staging/block-unscoped-git-add.py) to `.codex/hooks/block-unscoped-git-add.py`. It uses Python 3 and Git. Verify the launcher for the project's operating system and shell.
- Put two changed files in the disposable working tree and start with no staged changes. After trust review, ask Codex to submit `git add -A` as a standalone shell call. Verify the hook's denial and confirm `git diff --cached --name-only` is still empty. Check `git add --all` the same way.
- Ask Codex to run `git add -- task.txt`. Verify that `git diff --cached --name-only` lists only `task.txt` and `git status --short` still shows the unrelated change as unstaged. A report that the model chose to avoid a command does not show that Codex blocked a submitted call.

If Git reaches execution but reports a permission error on `.git/index.lock`, use the project's authorized Git write path. Report the hook decision and the staging outcome separately if the sandbox prevents an end-to-end pass.
