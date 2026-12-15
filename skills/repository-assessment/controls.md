# Project controls

Use only for authorized setup or assessment. Prefer extending a native dependency rule, compiler or existing checker with the same coverage. Keep one implementation per rule. In review mode use only the inventory below. No project code runs during inventory.

```sh
python3 -B "$SKILL/scripts/controls.py" inspect
```

Run from the project root. Set SKILL to this skill's absolute directory. Python 3.10+ runs the portable controls. Review the real source layout, dependency graph, package scripts, CI and existing checks. Name the operations, their users and an outcome that would disprove success. Preserve license headers, directives, mandatory documentation and the reason behind a constraint. Replace restatements with clearer names. Enforce a claimed constraint before removing its explanation.

## Managed public checks

Use bootstrap.py for a root-level Python check script that is new or contains only imports and docstrings. Review the core name, denied segments, project tools and existing debt first. Preserve custom command logic with the manual path below. All setup actions require implementation authority. From the root use one of these previews.

```sh
python3 -B "$SKILL/scripts/bootstrap.py" plan --entry validate.py --core pricing --deny storage --gate "python3 -B checks.py"
python3 -B "$SKILL/scripts/bootstrap.py" plan --entry validate.py --stack web --core pricing --deny storage --gate "tsc --noEmit"
python3 -B "$SKILL/scripts/bootstrap.py" plan --entry validate.py --stack go --core pricing --deny storage --gate "go vet ./..." --gate "go test ./..."
```

Plan inventories files and previews wiring without executing project commands. Python also lists violations. For mixed sources specify one supported stack. Use a single directory name and repeat --deny or --gate as needed. To install, change plan to apply --run after authorizing trusted checks. Add --adopt only for reviewed historical violations. Reuse requires the same entry, policy and checker bytes. Keep the entry in CI and protect .quality through review. Rerunning setup cannot expand the baseline. Custom, missing or linked control files need review.

Apply runs parsers, including the trusted TypeScript compiler for web or installed Go parser for Go. Apply requires --run. Proceed only when the commands and their dependencies are trusted, local and repeatable. Otherwise stop at plan. A prerequisite failure leaves controls uninstalled. Repair and repeat the command. Only a current Verification complete message confirms the full proof. The receipt records wiring only. Later use verify with the same arguments to exercise the project command. The process inherits permissions and environment. The disposable copy includes selected sources, the runner, policy and common configuration files. It is not a security sandbox. Use an isolated offline worker, installed native tools, and NODE_PATH pointing to a trusted module directory for TypeScript in the copy. Projects requiring extra fixtures, workspaces, services, privileged commands or installs need manual validation. Check the output for omissions. A failed check can leave setup installed. Inspect before retrying. Native lint, type, format and test gates remain separate requirements.

## Manual authorized installation

For a new project implement the first real path before setup. Keep validated data and business rules in the core, with one constructor or decoder rejecting invalid states before a write. Pass effects in through a narrow interface. Map external formats once at an adapter. Avoid creating layers without a dependency to separate. Exercise accepted and rejected inputs at the public boundary.

Use --manual-only solely when the public entry cannot be managed by bootstrap. This installs a checker and leaves setup pending until you wire and prove the public command. Use the actual core directory name and repeat --deny per prohibited import segment. Use init for new work or adopt to inventory and baseline existing violations after review. Each --gate is a trusted argument vector parsed with POSIX quoting, without shell expansion. Use --gate only for subordinate commands. The public CI entry point must invoke the checker and propagate failure. Never put that entry point in its own downstream gates. Keep existing checks reachable exactly once. The installer copies a project-owned check into .quality and leaves other files alone.

```sh
python3 -B "$SKILL/scripts/controls.py" init --manual-only --stack python --core domain --deny adapters --gate "python3 -B smoke.py"
python3 -B "$SKILL/scripts/controls.py" adopt --manual-only --stack web --core domain --deny adapters --gate "npm run check"
python3 -B "$SKILL/scripts/controls.py" adopt --manual-only --stack go --core domain --deny adapters --gate "go vet ./..." --gate "go test ./..."
python3 .quality/check.py check
```

Use one setup command. Prove the public command rejects a forbidden change in a disposable copy. A passing runner invoked separately leaves CI coverage unverified. Review the policy and run the last command locally and in CI after dependency setup. Keep existing gates required. With explicit permission, --github scaffolds a minimal read-only GitHub Actions workflow for Python or Go only when no workflows directory exists. Use it only if runner tools suffice and third-party actions meet policy. On other hosts or existing CI, add the same command to the current workflow after reviewing permissions. A YAML file cannot establish required status. Check branch rules and an actual run separately.

Retire resolved entries with `python3 .quality/check.py ratchet` in authorized cleanup. It rejects any new violation and requires the other gates to pass. Review baseline diffs like policy changes. Never regenerate a baseline to pass a check. Protect the policy and runner through normal review. Repeating setup does not refresh or overwrite them.

## Stack choices and limits

- Python uses AST imports, tokenized directives and compilation. Reuse configured Ruff format/check and mypy or Pyright where available. Compilation alone cannot check types.
- JS/TS uses a trusted project-local TypeScript compiler to parse static imports, exports and literal require/import calls, including type imports. Use existing lint, format and typecheck scripts. Use tsc --noEmit for a compatible tsconfig or checkJs for opted-in JS. No compiler is downloaded. Without TypeScript use existing ESLint import rules or report the gap.
- Go uses the installed Go 1.18+ toolchain and go/parser. Reuse gofmt (require empty gofmt -l output), vet and go test. Respect module and build constraints.
- Other stacks are inventory only. Check native configurations before proposing any changes. Consider dotnet build and format --verify-no-changes, cargo fmt --check and clippy, Gradle check or Maven verify, swift build and test, luac -p and Luacheck, or terraform fmt -check and validate in an initialized disposable environment. Do not claim these commands ran without evidence.

Scope is direct imports by segment, not transitive reachability, aliases resolved through config, dynamic construction or full module resolution. Python directives and imports use parser evidence. Web and Go checks cover common comment directives. Suppressions require a reviewed decision, never automatic removal. Baselines count occurrences by relative path, rule and statement context. Identical occurrences within one context can be indistinguishable. Check exclusions and symlinks before adoption. Review native formatters for files outside the scan. No runtime invariant follows from import checks alone.

In disposable copies try a forbidden import and a valid injected alternative, a suppression and ordinary comment, a different new violation after removing old debt, and an invalid input with unchanged external state. Report each boundary as enforced, verified, partial, unprotected, not applicable or unverified with command, observed evidence, limitations and any required decision. Never reduce the result to a score.

### Native gate examples

Choose only tools already supported by the repository. In a clean Python project with Ruff and mypy, append `--gate "ruff check domain" --gate "ruff format --check domain" --gate "mypy --strict domain"` to setup. For an existing project retain its type policy and formatter scope. Limit new native rules to reviewed paths when old failures would block unrelated work. Only the parser rules have an automatic debt baseline.

For a JavaScript project with configured ESLint, Prettier and TypeScript, use its package scripts for `prettier --check domain`, `eslint domain` and `tsc --noEmit`. Ensure the compiler includes domain and sets allowJs and checkJs when JS is in scope. A clean typecheck on excluded files provides no evidence. Use `no-undef` for JS in the existing ESLint config where appropriate.

For Go, pair vet and test with a project formatting command that fails for unformatted files. A POSIX example for the existing check script follows.

```sh
files=$(gofmt -l domain) || exit 1
if test -n "$files"
then
    printf 'Run gofmt on these files\n%s\n' "$files" >&2
    exit 1
fi
```

Check the native gate with one known bad file and one valid file. If a dependency, configuration or approval is missing, report that specific gap. Avoid installing new tools or reformatting unrelated files during assessment.
