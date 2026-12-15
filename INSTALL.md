# Install Coding Agent Playbook — Codex Edition

Connected setup requires Codex CLI plugin support and network access. Use Python 3.11+ or install tomli on older Python for existing config files. For offline use, choose `--bundled-skills` in a separate profile. See [publisher details](plugins/README.md#writing-and-design-providers).

This file is written for both humans and AI coding agents.

The intended experience is:

```text
Install this repo into my Codex setup:
https://github.com/ArcanEdge-AI/coding-agent-playbook-codex

Follow INSTALL.md. Use full install unless I explicitly ask for support-only mode.
Preserve my existing files with backups and report exactly what changed.
```

## What Gets Installed

A full install creates or updates this user-level structure:

```text
$CODEX_HOME/
  AGENTS.md
  .coding-agent-playbook-codex-managed-files.tsv
  agents/
    planner.toml
    engineer.toml
    reviewer.toml
    tester.toml
    docs.toml

$CODEX_HOME/skills/
  subagent-orchestration/
    SKILL.md
    references/
      model-routing.md
      subagents.md
  task-graph-orchestration/
    SKILL.md
    references/templates/task-graph.md
  worktree-lifecycle/
    SKILL.md
    references/
      worktrees.md
      templates/worktree-manifest.md
  feature-branch-lifecycle/
    SKILL.md
    references/
      branching-rule.md
  legacy-path-retirement/SKILL.md
  local-ci-preflight/
    SKILL.md
    agents/openai.yaml
    assets/
      LOCAL_VALIDATION.template.md
      AGENTS.local-validation.md
  aws-local-preflight/
    SKILL.md
    agents/openai.yaml
    assets/LOCAL_VALIDATION.aws.template.md
    references/moto-boundaries.md
  handoff/
    SKILL.md
    agents/openai.yaml
    references/context-contract.md
  session-cleanup/
    SKILL.md
    agents/openai.yaml
    references/post-session-cleanup-methodology.md
  multi-session-coordination/
    SKILL.md
    references/
      multi-session-coordination.md
      templates/active-work-record.md
  reference-doc-routing/
    SKILL.md
    references/
      README.md
      engineering-design.md
      runtime-resources.md
      reference-doc-routing.md
      templates/
        *.md
  senior-code-review/SKILL.md
```

Path resolution:

- `CODEX_HOME`: use `$CODEX_HOME` if set, otherwise `~/.codex`.
- `USER_SKILLS_HOME`: use `$CODEX_HOME/skills` unless explicitly overridden.
- On Windows, resolve equivalent user-home paths safely.

The installer also includes these self-contained workflow packages under the same skills root:

- `multi-role-repo-review`
- `repository-assessment`
- `platform-documentation`
- `technical-debt-auditor`
- `impeccable`
- `production-api-integration`
- `production-architecture-review`
- `production-code-quality`
- `production-database-integrity`
- `production-devops-release`
- `production-documentation-onboarding`
- `production-pass-orchestrator`
- `production-performance-review`
- `production-readiness-report`
- `production-reliability-observability`
- `production-security-review`
- `production-testing-qa`
- `production-ux-accessibility`

Their supporting files, licenses, and notices are managed and copied with each package. See [third-party attribution](THIRD_PARTY.md). Connected installs register Taste and Humanizer as publisher plugins outside this tree. Only bundled mode adds the four standalone packages described below. Impeccable's `reference/` directory is intentional and validated alongside the other skills' `references/` directories.

The installer copies Impeccable's skill and launchers. The launcher can fetch the engine associated with that skill release at first use under the invoking task's permissions. The four upstream helper contracts map to the existing Codex roles through bundled Markdown references. The two bundled Taste workflows use Node 22 and a local Chromium-based browser for responsive checks and screenshots. Set `CHROME_PATH` to the browser executable if it is outside the search paths. The optional documentation and audit Python helpers require Python 3.10 or newer.

### Companion marketplace plugin

Include the maintained **Intuitive Software Design** Codex marketplace plugin using [the companion plugin setup](plugins/README.md). Reuse an installed, enabled marketplace release. If missing, use the supported Codex plugin manager or `codex plugin add intuitive-software-design@openai-curated-remote` when that command is available. Preserve account and host permission requirements.

Version 1.5.0 provides nine additional skills. Keep those managed by the marketplace rather than copying an older local plugin into the standalone skills tree. Python installation success covers the 34 standalone skills and five agents, not the account's marketplace state. Verify and report companion setup separately; an unavailable or disabled companion is not a passing plugin check. Retire an older local registration only with authority for its exact removal.

## Install Modes

### Full install

Use this for normal installs and every normal update. It is the default when no mode flag is provided.

Full install:

- installs the global coding-agent instructions into `$CODEX_HOME/AGENTS.md`
- copies custom agent definitions into `$CODEX_HOME/agents/`
- copies standalone skill packages into `$CODEX_HOME/skills/`
- in connected mode, installs the official Taste and Humanizer plugins through Codex

The global instruction body is always installed inside one clearly marked Coding Agent Playbook — Codex Edition section. Existing content outside that section is preserved. Re-running a full install replaces the existing marked section instead of appending a duplicate.

### Installer feature map

To verify the installer locally, run `python install/install.py --full --bundled-skills` from the repository root in a disposable environment. Isolate the user home, `CODEX_HOME` and `USER_SKILLS_HOME` from the live installation. Use the same locations throughout the update check. This exercises bundled files without fetching newer releases.

| User goal | Starting state and action | Observable result |
| --- | --- | --- |
| Install the playbook | Start with an empty Codex home. Run the command once. | One marked section matches the global instructions. Bundled skills and agent profiles are present. |
| Update without losing my notes | Add a distinctive note outside the managed section and replace a line inside it with stale text. Run again. | The note survives exactly once. The current instructions replace the stale line. There is still one section. |
| Protect damaged instructions | In a separate disposable copy, remove only the closing marker. Run again. | The installer reports malformed markers, exits unsuccessfully and leaves the damaged file unchanged. |

Before changing the destination, the installer checks the five bundled role filenames and their declared identities and default routes. Each managed skill needs a `SKILL.md` with a top-level `name` matching its directory and a nonempty `description`. Use plain or quoted single-line text or an indented literal or folded block. This check covers the required fields, not the full YAML language. Unrelated profiles and skills in the destination are outside these checks.

### Connected provider checks

Use separate disposable user homes with dedicated CODEX_HOME directories and no inherited USER_SKILLS_HOME. On Windows isolate USERPROFILE too. Use a CLI profile with no personal credentials. These checks download public plugins.

| Step | Expected evidence |
| --- | --- |
| Run `python install/install.py --full --verify-skills` in an empty profile. | 30 registered and visible standalone skills. Each publisher route below appears exactly once. |
| In another profile run `--full --bundled-skills --verify-skills` first, then the connected command. | 34 standalone skills become 30. The four retired folders match their provider backup outside the skill tree. |
| Add a personal note outside the managed block and repeat connected setup with `--keep-config`. | The note survives, config bytes are unchanged and both publishers remain visible. |
| In separate profiles edit a bundled Taste skill or set the Taste plugin to disabled before migration. | Setup stops. Compare the original files and disabled setting byte for byte. |

Run `python install/check_marketplace.py taste-skill@taste-skill` and `python install/check_marketplace.py humanizer@humanizer`. Expect `taste-skill:design-taste-frontend` and `humanizer:humanizer`. Check the actual registered paths and fresh catalog. No bare duplicates or local site routes should appear. For behavioral validation try the [approval briefs](codex-prompts/taste-sites.md) in disposable sites. Registration alone cannot establish design quality.

### Managed files

After a successful run, the installer records every managed support-file path and source SHA-256 in `$CODEX_HOME/.coding-agent-playbook-codex-managed-files.tsv`. For refreshed skills the source is the staged release package.

| Target condition | Installer action |
| --- | --- |
| Current managed support file matches its source. | Leave it unchanged. |
| Current managed support file differs, including a locally customized copy. | Back up the existing copy, then replace it with the current source. |
| Previously managed file was removed upstream and still matches its recorded hash. | Back it up, then retire it. |
| Previously managed file was removed upstream but its content was customized. | Preserve it and report a warning. |
| File was never recorded as managed and has no current source at that target. | Preserve it. |

An existing `.codex-agent-playbook-managed-files.tsv` is migrated after a successful update. On the first manifest-aware run, there is no prior ownership record: preserve unlisted files rather than guessing that they belong to the playbook.

When `USER_SKILLS_HOME` is not explicitly set, an update also migrates previously managed skill files from the former `$HOME/.agents/skills` default. Exact hash matches are backed up and retired after the new `$CODEX_HOME/skills` packages are installed; customized legacy files are preserved with a warning.

### Standalone local-CI routing migration

Full installs now carry the default local-validation route inside the managed global instructions and install the complete `local-ci-preflight` package. The installer still preserves instructions outside its marked section; it does not guess ownership of a separately installed routing block.

If this setup previously installed a standalone `local-ci-preflight:start` / `local-ci-preflight:end` block, reconcile it as a separate, authorized migration:

1. Complete a full install. Verify the managed global body matches the current source, includes the local-validation route, and all current managed support files match their source hashes.
2. Back up the installed `AGENTS.md`. Verify there is exactly one well-formed standalone block and its body exactly matches `skills/local-ci-preflight/assets/AGENTS.local-validation.md`.
3. Only then remove that exact superseded block. Preserve all other instructions outside the managed section. Recheck the canonical route, source parity, and repeat-install behavior.

Preserve and report a customized, malformed, or ambiguous block instead of deleting it. Do not retire standalone routing during support-only installation or when canonical global routing has not been verified. Fresh installs need no standalone block.

### Retired profile aliases

The duplicate `*-luna.toml` profiles have been removed. Use `planner`, `engineer`, `reviewer`, `tester`, and `docs`. Update custom prompts or configuration that still select a corresponding `*_luna` name or `*-luna.toml` path. Each standard profile supplies a reusable role perspective and a default model and effort. For per-task selection and profile precedence, see the [routing policy](skills/subagent-orchestration/references/model-routing.md).

The existing manifest cleanup backs up and retires unchanged managed copies during an update. Customized or unlisted copies remain for manual review. The installer does not rewrite custom prompts or configuration; review those references before removing a preserved copy.

### Support-only install

Use this only when the user explicitly requests support-only mode and confirms that the full global instructions already live in Codex Personalization > Custom instructions. Do not infer support-only mode merely because an older installation or an existing `AGENTS.md` is present.

Support-only install:

- does not duplicate the full global instructions into `$CODEX_HOME/AGENTS.md`
- adds only a short reference-map pointer if useful
- still copies self-contained skills and custom agent definitions
- still updates the managed-file manifest and safely retires unchanged files removed from later playbook releases

## Optional pstack port

Lauren Tan created [pstack for Cursor](https://github.com/cursor/plugins/tree/main/pstack). Our [optional Codex port](plugins/pstack-local/README.md) is an unofficial adaptation maintained by ArcanEdge AI. The installer keeps this local plugin separate from the 34 standalone skills and from Intuitive Software Design. Use a Codex CLI with local marketplace, plugin listing and prompt inspection support.

From the repository root on Windows run:

```powershell
py -3 install/install.py --full --bundled-skills --with-pstack
```

On macOS or Linux use `python3 install/install.py --full --bundled-skills --with-pstack`. The PowerShell launcher accepts `-WithPstack`. Support-only mode also accepts the option. The standard Windows double-click launcher updates an opted-in installation but does not opt users in.

- **First install.** The installer verifies the bundled checksums, stages the marketplace in `$CODEX_HOME/playbook-pstack` and uses Codex to install `pstack-codex@pstack-local`. If you already registered the original local port, the explicit option moves a matching registration to the managed directory and preserves the original source. Back up customizations before changing registrations.
- **Updates.** Get the latest playbook and rerun the normal installer. An enabled managed installation follows the reviewed bundle, even with `--bundled-skills`. Updates do not poll Cursor or run a background job. An unchanged installation is verified in place. Disabled or removed registrations stay inactive. Use `--without-pstack` or `-WithoutPstack` to skip it for one run. Use this with `--keep-config` if a registration change would be needed.
- **Recovery.** The installer refuses downgrades and unexpected package or active cache changes. Close other Codex writers during updates. The installer prints the backup directory for private configuration and plugin files. On activation failure it attempts to restore them. The standalone playbook installation happens first and remains installed. Keep backups private.
- **Verification.** Check `codex plugin list --marketplace pstack-local --json` for the installed version and enabled state. The installer verifies registered skill names and paths and checks the automatic catalog separately. Expect 63 registered plugin skills and 35 automatic entries from these packages (34 standalone plus setup). In a new session try `$pstack-codex:poteto-help`.
- **Removal.** Run `codex plugin remove pstack-codex@pstack-local`. If the marketplace belongs solely to this installation, run `codex plugin marketplace remove pstack-local`. Preserve any custom files before manually removing the managed directory. Later installs require explicit opt-in to register it again.

## Refresh Third-Party Skills

Normal full and support-only installations register the [publisher marketplaces](plugins/README.md#writing-and-design-providers), install missing plugins and reuse enabled ones. Codex manages those plugins. The Windows double-click installer uses this connected mode. A dry run stages Impeccable and previews provider migration without installing or verifying plugins. Use `--keep-config` to require existing publisher registrations.

| Mode | Installed sources |
| --- | --- |
| Connected | 30 standalone skills including checksum-verified [Impeccable](https://github.com/pbakaus/impeccable/releases), plus `taste-skill@taste-skill` and `humanizer@humanizer` |
| Bundled | 34 standalone skills. Includes the checkout’s `design-taste-frontend`, `humanizer`, `taste-new-website` and `taste-redesign-website` alongside the bundled Impeccable release. |

Both new sites and redesigns use **one** official skill, `taste-skill:design-taste-frontend`. Use the [optional playbook briefs](codex-prompts/taste-sites.md) for staged approval, protected content and matching before/after checks. Those extra steps are playbook preferences. The official plugin does not register the two custom workflow names. No local Taste package is needed in connected mode.

On migration the installer checks the previous manifest and moves unchanged standalone providers into a unique `playbook-provider-backup-*` folder under CODEX_HOME before activating replacements. Modified, linked or unmanaged files, disabled providers and detected conflicts require review. Leave the existing installation intact until you have chosen how to reconcile them. Acquisition errors can leave marketplace registrations. Inspect CLI state and backups before retrying. The installer never silently falls back to another publisher. Plugin visibility is required for connected installation.

For a pinned or offline install add `--bundled-skills` (`-BundledSkills` in PowerShell). Use a separate home if plugins are already enabled. Keep both legacy Taste workflows with their bundled sibling. Do not enable those local extras in a connected profile. The installer still checks bundled resources without executing downloaded scripts.

### Restore a previous bundled release

Reverting a playbook change restores the repository files. To restore an existing installation to the exact versions in an earlier checkout, use its bundled skills. Keep older bundled releases in a separate profile from active publisher plugins.

1. Make a backup directory outside your configured skills directory. For a return to [PR #12](https://github.com/ArcanEdge-AI/coding-agent-playbook-codex/pull/12), move the installed `design-taste-frontend`, `humanizer`, and `impeccable` folders into that backup. This preserves local additions and keeps the older installer from scanning files added by the newer releases.
2. From a checkout of the previous revision, run `python install/install.py --full --bundled-skills` with the same `CODEX_HOME` and skills directory. Use `--support-only` if that was your previous mode. The PR #12 revision is `9b717d696274a80028489dafca3647aa3d17db79`.
3. Verify the reported managed-file check and start a new Codex session. Recover any personal additions you need from the backup.

## Human Install

Clone the repository and run the standard-library Python installer. It requires Python 3.8 or newer and no third-party packages. The PowerShell and Bash launchers run the same installer. It [checks for current stable skill releases](#refresh-third-party-skills) by default.

### macOS / Linux / WSL

```bash
git clone https://github.com/ArcanEdge-AI/coding-agent-playbook-codex.git
cd coding-agent-playbook-codex
python3 install/install.py --full
```

Support-only mode:

```bash
python3 install/install.py --support-only
```

### Windows

For the connected full edition, extract the repository and double-click `install/Install and verify.cmd`. This uses Python 3.8+ and requires the Codex CLI on PATH. It checks the installed full instructions, reports an active override and requires all connected skills to appear in the prompt. Read [how automatic path compression changes config.toml](#verify-the-model-visible-catalog) before installation. To leave configuration unchanged, run `py -3 install/install.py --full --bundled-skills --verify-skills --keep-config` instead.

```powershell
git clone https://github.com/ArcanEdge-AI/coding-agent-playbook-codex.git
cd coding-agent-playbook-codex
py -3 install/install.py --full
```

Support-only mode:

```powershell
py -3 install/install.py --support-only
```

### Windows CLI readiness

A successful install verifies the selected files and discovery checks. Shell execution is a separate check. During normal discovery the installer reports the two known ignored user keys below only when the CLI identifies them in a user configuration warning. This adds no CLI request. Silence does not establish that every setting is valid.

Double-click `install/Diagnose.cmd` or run this from the repository root in native Windows PowerShell.

```powershell
.\install\install.ps1 -Diagnose -KeepConfig
```

The equivalent Python command is `py -3 install/install.py --diagnose --keep-config`. Diagnostics run independently of installation. They use the Codex CLI on PATH, its active CODEX_HOME and managed requirements in disposable working directories. They do not fetch playbook releases, install plugins, submit inference requests or change Windows services. Codex itself can access managed configuration and maintain local state. If policy or dependencies are unavailable offline, treat readiness as unverified. Desktop, WSL and project overrides may behave differently.

- The CLI must support managed permission profiles and Windows PowerShell must be available. Under `:read-only`, a child must read a random marker and catch access denied for both overwrite and creation. The parent checks the original bytes and absence of the second file. A separate `:workspace` child must create that file with the expected bytes. This exercises local file access only. Launch failure, timeout and missing output cannot pass.
- The elevated provisioning failure can trigger temporary trials of explicit MXC and then `--enable prefer_mxc`. Both trials must pass the same checks with managed configuration. A successful trial leaves a failing default unresolved until a repair is saved and rechecked. No other sandbox error triggers this recovery.
- Exit 0 means the checks passed, or a requested `-DryRun` preview completed without probes or changes. Exit 1 means diagnosis or repair is incomplete. Exit 2 covers unsupported platforms and invalid options. A diagnostic failure does not uninstall anything. Development notices for `compress_skill_paths` and `prefer_mxc` are informational.

#### Optional repairs

Close other Codex writers. Confirm this is your user profile and consider other clients sharing it. Choose only the repair you want. These are separate opt-ins. Neither can be combined with `-KeepConfig`. Use Python 3.11+ or an available `tomli` parser for edits.

```powershell
.\install\install.ps1 -Diagnose -RepairConfig
.\install\install.ps1 -Diagnose -PreferMxc
```

- `--repair-config` removes only simple top-level boolean assignments for `ComputerUseAllowForbiddenTargets` and `experimental_use_rmcp_client` that this CLI explicitly reports as ignored in this user's config.toml. It checks the parsed change and re-reads CLI configuration. It preserves unrelated keys, including MCP settings. Review ambiguous syntax manually. A subsequent shell failure is reported separately.
- `--prefer-mxc` can add `prefer_mxc = true` under `[features]` only after the specific provisioning failure, successful trials and eligibility checks. It leaves an existing preference alone, including explicit false. It retains `[windows] sandbox = "elevated"`, access mode and approval policy. A healthy default needs no change. The final check uses fresh CLI processes with no trial overrides. The original service may still be unavailable.

Review [OpenAI's Windows sandbox guidance](https://learn.chatgpt.com/docs/windows/windows-sandbox) first. MXC depends on native capabilities and policy, including `windows.allow_mxc`. Network behavior, child process lifetime and denied-read glob timing can differ. Ask your administrator about restrictions. Do not relax policy to pass a check.

Each repair stages UTF-8 bytes beside the original, preserving unrelated formatting, comments, BOM and line endings. For an existing file, the installer verifies the owner, DACL protection and ordered access rules on an empty sibling before writing configuration bytes. If permissions cannot be matched, the repair stops. Windows file replacement saves the original under the reported `config.toml.bak.*` name in CODEX_HOME. Keep backups private. After a failed recheck the installer restores the prior state when safe. If another writer changed the file or recovery was interrupted, compare the current file with the backup before restoring individual settings. Preserve later changes. Rerun `-Diagnose -KeepConfig` after recovery.

## Agent Install Instructions

When an AI coding agent is asked to install this repo, it should:

1. Clone or fetch the repository from the provided URL.
2. Read this `INSTALL.md` file first.
3. Resolve `CODEX_HOME` and `USER_SKILLS_HOME`.
4. Inspect existing target files before writing.
5. Back up any existing file before changing it.
6. Use full install for both installation and update unless the user explicitly asks for support-only mode. Existing global instructions, markers, or support files are not permission to change modes.
7. Run `install/install.py` in the selected mode. It checks the official skill releases and manages marked instructions, backups, the manifest, retirement, and validation.
8. Validate the installed files.
9. Report the installed versions, other changes, skips, and backup locations.

Do not modify arbitrary repositories during installation. Only use a temporary clone of this repository and user-level Codex configuration locations.

## First-run hook setup

Both install modes ship the [project hook procedure](skills/local-ci-preflight/references/project-hooks.md) and the staging example with `local-ci-preflight`. The installer copies these files as skill resources. Hook configuration and activation happen separately in the project that needs the rule.

1. Open the target repository in Codex after installation. Use the [first guardrail prompt](README.md#set-up-your-first-guardrail) with a concrete failure, or try the staging pilot in a disposable repository.
2. Inspect the hook definition and script the agent prepared. Review and trust the hook using **Settings → Hooks** in desktop Codex or `/hooks` in the CLI. Follow the same review process when Codex requests trust again after an update.
3. Ask the agent to run the rejected and allowed cases through Codex and check the resulting state. A copied script, a listed hook, and a verified hook are different states.

## Validation Checklist

After installation, verify:

- `$CODEX_HOME/AGENTS.md` exists or was intentionally left as a pointer-only file.
- `$CODEX_HOME/.coding-agent-playbook-codex-managed-files.tsv` exists and lists every current managed support file once.
- The installed `local-ci-preflight` package contains `references/project-hooks.md` and its staging example assets.
- `$CODEX_HOME/skills/reference-doc-routing/references/engineering-design.md` exists.
- `$CODEX_HOME/skills/reference-doc-routing/references/runtime-resources.md` exists.
- `$CODEX_HOME/skills/reference-doc-routing/references/templates/repository-AGENTS.md` exists.
- `$CODEX_HOME/skills/reference-doc-routing/references/reference-doc-routing.md` exists.
- `$CODEX_HOME/skills/subagent-orchestration/references/model-routing.md` exists.
- `$CODEX_HOME/skills/subagent-orchestration/references/subagents.md` exists.
- `$CODEX_HOME/skills/worktree-lifecycle/references/worktrees.md` exists.
- `$CODEX_HOME/skills/worktree-lifecycle/references/templates/worktree-manifest.md` exists.
- `$CODEX_HOME/skills/feature-branch-lifecycle/references/branching-rule.md` exists.
- `$CODEX_HOME/skills/multi-session-coordination/references/multi-session-coordination.md` exists.
- `$CODEX_HOME/skills/multi-session-coordination/references/templates/active-work-record.md` exists.
- `$CODEX_HOME/skills/task-graph-orchestration/references/templates/task-graph.md` exists.
- `$CODEX_HOME/agents/planner.toml` exists.
- `$CODEX_HOME/agents/engineer.toml` exists.
- `$CODEX_HOME/agents/reviewer.toml` exists.
- `$CODEX_HOME/agents/tester.toml` exists.
- `$CODEX_HOME/agents/docs.toml` exists.
- Every current playbook-managed `agents/*.toml` file explicitly defines `model` and `model_reasoning_effort`; unrelated user profiles are outside this validation scope.
- Installed reporting guidance preserves parent and peer task settings and omits destination-setting overrides from reports.
- Each of the five bundled roles has one standard profile with an approved default model and effort. The installer checks those profile defaults. The main agent verifies the effective route when a helper runs. [Default routes and per-task selection](skills/subagent-orchestration/references/model-routing.md)
- The installer does not change the main agent's configuration.
- `$CODEX_HOME/skills/subagent-orchestration/SKILL.md` exists.
- `$CODEX_HOME/skills/task-graph-orchestration/SKILL.md` exists.
- `$CODEX_HOME/skills/worktree-lifecycle/SKILL.md` exists.
- `$CODEX_HOME/skills/feature-branch-lifecycle/SKILL.md` exists.
- `$CODEX_HOME/skills/legacy-path-retirement/SKILL.md` exists.
- `$CODEX_HOME/skills/local-ci-preflight/` contains `SKILL.md`, `agents/openai.yaml`, `assets/LOCAL_VALIDATION.template.md`, and `assets/AGENTS.local-validation.md`.
- Full global instructions include the default local-validation route. An intentionally unconfigured project template is not a passing validation result; optional adapters do not replace required native profiles or remote acceptance.
- `$CODEX_HOME/skills/handoff/references/context-contract.md` exists.
- `$CODEX_HOME/skills/session-cleanup/references/post-session-cleanup-methodology.md` exists.
- `$CODEX_HOME/skills/multi-session-coordination/SKILL.md` exists.
- Each `SKILL.md` has `name` and `description` frontmatter.
- Every local resource path referenced by a skill resolves inside that skill package.
- TOML agent files are parseable if a TOML parser is available.
- Every current manifest entry matches its source SHA-256, including staged release files.
- Every formerly managed path was either absent, backed up and retired unchanged, or preserved with an explicit customization warning.

## Uninstall

This project does not currently ship an automatic uninstall command.

To remove the installed playbook manually:

1. Resolve the actual `CODEX_HOME` and `USER_SKILLS_HOME` used for installation. Preserve the manifest until the owned file targets are identified.
2. Inspect the manifest entries and the marked section in `AGENTS.md`. Do not infer ownership of a whole `agents/` or skill directory from its name.
3. Back up the files selected for removal. Preserve unrelated files, backups, and customized copies unless the user explicitly authorizes their removal. A manifest hash mismatch requires review, not automatic deletion.
4. Remove only the verified playbook-owned files. Remove a package directory only after confirming it contains no remaining user files or valuable artifacts; never recursively delete the entire skills or agents root.
5. If removing global instructions, delete only the section between the playbook start/end markers. Preserve all content outside it. Do not delete the entire `AGENTS.md` file merely because it contains the section.
6. After verifying the selected removals, remove the managed-file manifest only if no managed files remain. If customized files are retained, preserve the manifest as ownership evidence and report the remaining paths.

## Verify the model-visible catalog

After a real install, the installer checks the enabled names and source paths from Codex `skills/list` and separately reads the developer skill catalog from `codex debug prompt-input` in a temporary directory. A skill mentioned only in instructions does not count. This checks the default CLI context. Projects, models, plugins and other clients can change what reaches a particular session. Discovery does not establish that a workflow was used.

With no CLI, a standalone bundled file install reports visibility as unverified. Require the check with `python install/install.py --full --bundled-skills --verify-skills` or the PowerShell launcher's `-VerifySkills`. A failed check exits nonzero after file installation. It does not roll back the files. Dry runs skip discovery.

If the default prompt omits registered playbook skills, the installer checks `codex features list`. On supported versions it tries the experimental `compress_skill_paths` feature for one diagnostic command. Only if that trial restores every required entry does it stage a persistent change through `codex features enable compress_skill_paths`. This can change an existing false value to true. Use `--keep-config` (PowerShell `-KeepConfig`) to report the failure without changing settings.

The installer backs up an existing config.toml beside the original and repeats registration and visibility checks without feature overrides. If verification fails, it restores the previous state unless the file changed concurrently. To undo a successful repair, restore the previous feature value or remove the new key. Preserve any subsequent configuration edits. Start a fresh session after installation. The CLI may warn that the feature is under development.

Connected setup registers publisher plugins via Codex. The installer never saves the rendered prompt. It does not automatically submit an inference request. For an independent live check, ask a new session to list its injected user skill names without tools or file access. Compare the answer externally against the bundled skill directories.
