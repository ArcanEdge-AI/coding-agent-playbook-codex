"""Optional native Windows CLI checks. Never relay raw CLI output or TOML."""

from __future__ import annotations

import base64
import os
import re
import secrets
import shutil
import subprocess
import tempfile
from pathlib import Path

IGNORED = {"ComputerUseAllowForbiddenTargets", "experimental_use_rmcp_client"}
reported = set()


class DiagnosticError(ValueError):
    """Only fixed, non-sensitive messages may be shown to the user."""


def require(condition, reason):
    if not condition:
        raise DiagnosticError(reason)


def ignored_keys(home, summary):
    """Match the CLI's user-layer warning, never a config value or project warning."""
    if not home or not isinstance(summary, str):
        return set()
    found = set()
    for line in summary.splitlines():
        match = re.fullmatch(r"\s*user \((.+)\): `(\w+)` is ignored\.", line)
        if match and match[2] in IGNORED:
            try:
                if Path(match[1]).samefile(Path(home) / "config.toml"):
                    found.add(match[2])
            except (OSError, ValueError):
                continue
    return found


def report_ignored(home, summary):
    for key in sorted(ignored_keys(home, summary) - reported):
        print(f"WARN - CLI ignores user setting {key}. Review config.toml before cleanup.")
        reported.add(key)


def settings(cli, cwd, home):
    from skill_visibility import app_requests

    warnings = set()

    def collect(source, summary):
        if source and Path(source).samefile(home):
            warnings.update(ignored_keys(source, summary))

    config, policy = app_requests(
        [cli, "app-server"],
        cwd,
        [("config/read", {"includeLayers": False}), ("configRequirements/read", {})],
        collect,
        expected_home=home,
    )
    require(
        "requirements" in policy
        and (policy["requirements"] is None or isinstance(policy["requirements"], dict)),
        "Managed requirements unavailable.",
    )
    require(
        not warnings
        or all(
            config.get("origins", {}).get(key, {}).get("name", {}).get("type") == "user" for key in warnings
        ),
        "Ambiguous source for ignored settings. Review configuration layers.",
    )
    return warnings, config["config"], policy["requirements"] or {}


def parse(data):
    try:
        import tomllib
    except ImportError:
        try:
            import tomli as tomllib
        except ImportError:
            raise DiagnosticError("Safe editing requires Python 3.11+ or tomli.") from None
    return tomllib.loads(data.decode("utf-8-sig"))


def edit(data, remove=(), prefer=False):
    """Edit only simple boolean lines. Reject ambiguous matches via a full semantic diff."""
    expected = parse(data)
    bom = data[:3] if data.startswith(b"\xef\xbb\xbf") else b""
    text = data[len(bom) :].decode("utf-8")
    newline = "\r\n" if "\r\n" in text else "\n"
    for key in sorted(remove):
        require(
            key in IGNORED and type(expected.get(key)) is bool,
            "Ignored key has an unsupported value. Review manually.",
        )
        pattern = rf"(?m)^([ \t]*){key}[ \t]*=[ \t]*(?:true|false)([ \t]*(?:#[^\r\n]*)?)(\r?\n|$)"
        text, count = re.subn(pattern, lambda m: m[1] + m[2] + m[3] if "#" in m[2] else "", text)
        require(count == 1, "Ambiguous setting. Review manually.")
        del expected[key]
    if prefer:
        features = expected.setdefault("features", {})
        require(
            isinstance(features, dict) and "prefer_mxc" not in features, "Preserving existing MXC selection."
        )
        features["prefer_mxc"] = True
        line = "prefer_mxc = true" + newline
        header = re.search(r"(?m)^[ \t]*\[features\][ \t]*(?:#[^\r\n]*)?(?:\r?\n|$)", text)
        if header:
            pos = header.end()
            text = text[:pos] + ("" if text[:pos].endswith("\n") else newline) + line + text[pos:]
        else:
            text += (newline if text and not text.endswith("\n") else "") + "[features]" + newline + line
    result = bom + text.encode("utf-8")
    require(parse(result) == expected, "Unsafe TOML change. Review manually.")
    return result


def snapshot(path):
    try:
        info = path.lstat()
    except FileNotFoundError:
        return None
    require(
        path.is_file()
        and not path.is_symlink()
        and info.st_nlink == 1
        and not getattr(info, "st_file_attributes", 0) & 0x400,
        "Linked or nonstandard configuration. Review manually.",
    )
    return path.read_bytes()


def replace_file(path, staged, backup):
    # Keep the displaced file for recovery. The replacement already has a verified DACL.
    import ctypes
    from ctypes import wintypes

    replace = ctypes.WinDLL("kernel32", use_last_error=True).ReplaceFileW
    replace.argtypes = [wintypes.LPCWSTR] * 3 + [wintypes.DWORD, wintypes.LPVOID, wintypes.LPVOID]
    replace.restype = wintypes.BOOL
    if not replace(str(path), str(staged), str(backup) if backup else None, 0, None, None):
        raise ctypes.WinError(ctypes.get_last_error())


def create_config(path, updated, verify):
    import windows_acl

    with tempfile.TemporaryDirectory(dir=path.parent) as folder:
        stage = Path(folder) / "config.toml"
        stage.write_bytes(updated)
        source = stage.stat()
        require(source.st_ino, "Cannot identify staged configuration.")
        access = windows_acl.identity(stage)
        stage.rename(path)  # Windows refuses an occupied destination.

        def check(expected):
            require(
                snapshot(path) == updated and os.path.samestat(source, path.stat()),
                "Concurrent changes preserved. Review configuration.",
            )
            current = windows_acl.identity(path)
            require(
                windows_acl.matches_promotion(access, current) if expected is None else current == expected,
                "Configuration permissions changed. Review manually.",
            )
            return current

        installed = None
        try:
            installed = check(None)
            verify()
            check(installed)
        except BaseException:
            check(installed)
            path.unlink()
            print("Recheck failed. Restored prior configuration.")
            raise


def commit(path, original, updated, verify):
    import windows_acl

    if original is None:
        return create_config(path, updated, verify)

    backup = path.with_name("config.toml.bak." + secrets.token_hex(8))

    def restore_missing(error, data, access):
        # ERROR_UNABLE_TO_MOVE_REPLACEMENT_2 leaves the displaced file at
        # its backup name. Only recover inside the failed replacement step.
        if getattr(error, "winerror", None) != 1177 or snapshot(path) is not None:
            return False
        require(snapshot(backup) == data, "Recovery copy changed. Review manually.")
        with windows_acl.sibling(backup, data, access) as stage:
            stage.rename(path)  # Exclusive on Windows. Keep the backup.
        return True

    saved = original
    replaced = False
    attempted = False
    try:
        access = installed_access = windows_acl.identity(path)
        with windows_acl.sibling(path, updated, access) as stage:
            require(
                snapshot(path) == original and windows_acl.identity(path) == access,
                "Configuration changed. Retry after closing other writers.",
            )
            print("Recovery filename in CODEX_HOME:", backup.name)
            attempted = True
            replace_file(path, stage, backup)
            replaced = True
        installed_access = windows_acl.identity(path)
        saved = snapshot(backup)
        require(saved == original, "Concurrent edit saved in recovery copy.")
        require(
            installed_access == access and windows_acl.identity(backup) == access,
            "Configuration permissions changed during replacement.",
        )
        require(
            snapshot(path) == updated and windows_acl.identity(path) == installed_access,
            "Configuration changed before verification.",
        )
        verify()
        require(
            snapshot(path) == updated and windows_acl.identity(path) == installed_access,
            "Configuration changed during verification.",
        )
        require(
            snapshot(backup) == original and windows_acl.identity(backup) == access,
            "Recovery copy changed during verification. Review manually.",
        )
    except BaseException as error:
        if not replaced:
            if not attempted or not backup.exists():
                raise
            if restore_missing(error, original, access):
                require(
                    snapshot(path) == original and windows_acl.identity(path) == access,
                    "Check restored configuration and permissions.",
                )
                print("Replacement interrupted. Restored prior configuration.")
                raise
        if snapshot(path) != updated or windows_acl.identity(path) != installed_access:
            raise DiagnosticError("Concurrent changes preserved. Review configuration and any backup.")
        # The backup retains the permissions that apply to its original bytes.
        require(
            saved is not None and snapshot(backup) == saved and windows_acl.identity(backup) == access,
            "Recovery copy missing or changed. Review manually.",
        )
        with windows_acl.sibling(backup, saved, access) as stage:
            require(
                snapshot(path) == updated and windows_acl.identity(path) == installed_access,
                "Concurrent edit preserved. Review the backup.",
            )
            displaced = backup.with_suffix(backup.suffix + ".rollback")
            try:
                replace_file(path, stage, displaced)
            except OSError as failure:
                if not restore_missing(failure, saved, access):
                    raise
            require(snapshot(displaced) == updated, "Concurrent edit retained in the .rollback copy.")
            require(
                snapshot(path) == saved and windows_acl.identity(path) == access,
                "Check restored data and permissions against the recovery copy.",
            )
            displaced.unlink()
        print("Recheck failed. Restored prior configuration.")
        raise


def run(cli, cwd, *args):
    return subprocess.run(
        [cli, *args], cwd=cwd, check=False, stdin=subprocess.DEVNULL, capture_output=True, timeout=60
    )


# A successful child must observe both access denials. A launch failure never counts.
# Use cmdlets so the same probes work under PowerShell ConstrainedLanguage.
READ = r"""
$ErrorActionPreference = 'Stop'
if ((Get-Content -Raw -LiteralPath .\marker.txt) -cne 'TOKEN') {exit 10}
try { Set-Content -NoNewline -Encoding Ascii -LiteralPath .\marker.txt -Value 'changed'; exit 11 }
catch [System.UnauthorizedAccessException] {}
try { Set-Content -NoNewline -Encoding Ascii -LiteralPath .\create.txt -Value 'changed'; exit 12 }
catch [System.UnauthorizedAccessException] {}
Write-Output 'READ_TOKEN'
"""
WRITE = r"""
$ErrorActionPreference = 'Stop'
if ((Get-Content -Raw -LiteralPath .\marker.txt) -cne 'TOKEN') {exit 10}
Set-Content -NoNewline -Encoding Ascii -LiteralPath .\create.txt -Value 'TOKEN'
Write-Output 'WRITE_TOKEN'
"""


def probe(cli, flags=()):
    shell = Path(os.environ["SystemRoot"]) / "System32/WindowsPowerShell/v1.0/powershell.exe"
    require(shell.is_file(), "Windows PowerShell unavailable.")
    with tempfile.TemporaryDirectory() as tmp:
        cwd = Path(tmp)
        token = secrets.token_hex(16)
        marker, created = cwd / "marker.txt", cwd / "create.txt"
        marker.write_bytes(token.encode())
        for profile, script, prefix in [(":read-only", READ, "READ_"), (":workspace", WRITE, "WRITE_")]:
            # Keep the fixed script intact through npm's Windows command shim.
            payload = base64.b64encode(script.replace("TOKEN", token).encode("utf-16-le")).decode("ascii")
            result = run(
                cli,
                cwd,
                *flags,
                "sandbox",
                "--include-managed-config",
                "--permission-profile",
                profile,
                "--",
                str(shell),
                "-NoProfile",
                "-NonInteractive",
                "-EncodedCommand",
                payload,
            )
            require(marker.read_bytes() == token.encode(), "Marker changed. Stop and inspect sandbox policy.")
            if profile == ":read-only":
                require(not created.exists(), "Unexpected creation in read-only mode. Stop and review.")
                if (
                    result.returncode
                    and b"app runtime provisioning service is unavailable; refusing helper fallback"
                    in result.stderr
                ):
                    return False
            require(
                result.returncode == 0 and (prefix + token).encode() in result.stdout.splitlines(),
                f"{profile} probe inconclusive or blocked. Check CLI support and policy.",
            )
        require(created.read_bytes() == token.encode(), "Workspace control failed.")
    return True


def recover(cli, cwd, path, original, config, policy, persist, listing):
    windows = config.get("windows") or {}
    require(
        windows.get("sandbox") == "elevated", "Elevated fallback not confirmed. Preserving sandbox selection."
    )
    require(
        windows.get("allow_mxc") is not False and policy.get("allowMxc") is not False,
        "MXC prohibited by configuration or policy.",
    )
    features = config.get("features") or {}
    require(
        "prefer_mxc" not in features and "prefer_mxc" not in (policy.get("featureRequirements") or {}),
        "Existing or managed MXC selection preserved. Review with the administrator.",
    )
    require(
        listing.returncode == 0
        and any(
            line.split()[:1] == [b"prefer_mxc"]
            and line.split()[-1] == b"false"
            and not {b"removed", b"deprecated"}.intersection(line.split())
            for line in listing.stdout.splitlines()
        ),
        "MXC preference unavailable or already active.",
    )
    # Explicit selection must succeed without legacy fallback under managed requirements.
    print("Checking explicit MXC with managed requirements. Policy or host support may prevent startup.")
    require(probe(cli, ("-c", "windows.sandbox=mxc")), "Explicit MXC failed or is prohibited.")
    require(probe(cli, ("--enable", "prefer_mxc")), "Temporary preference did not restore execution.")
    print("PASS - MXC and process-only prefer_mxc trials. Elevated provisioning remains unresolved.")
    require(persist, "Saved defaults still fail. Review compatibility before opting in with --prefer-mxc.")

    def verify():
        _, current, _ = settings(cli, cwd, path.parent)
        require(
            (current.get("features") or {}).get("prefer_mxc") is True
            and current.get("windows") == windows
            and probe(cli),
            "Saved preference did not restore normal sandbox operation.",
        )

    commit(path, original, edit(original or b"", prefer=True), verify)
    print("PASS - prefer_mxc saved and verified with the existing elevated fallback.")


def diagnose(args, home):
    if args.dry_run:
        print("Preview only. Configuration and runtime unverified. No probes or changes.")
        return 0
    if os.name != "nt":
        print("UNAVAILABLE - native Windows diagnostics require Windows.")
        return 2
    return windows_checks(args, home)


def windows_checks(args, home):
    try:
        cli = shutil.which("codex")
        require(
            cli and os.environ.get("CODEX_HOME", "default").strip(),
            "Codex CLI unavailable or CODEX_HOME is empty.",
        )
        path = home / "config.toml"
        original = snapshot(path)
        with tempfile.TemporaryDirectory() as cwd:
            version = run(cli, cwd, "--version")
            match = re.fullmatch(rb"codex(?:-cli)? (\d+\.\d+\.\d+(?:-[a-z]+\.\d+)?)", version.stdout.strip())
            require(version.returncode == 0 and match, "Unknown Codex CLI version. Review manually.")
            print("Windows CLI diagnostics", match[1].decode())
            keys, config, policy = settings(cli, cwd, home)
            for key in sorted(keys):
                print("WARN - CLI confirms ignored user setting", key)
            if args.repair_config and keys:
                require(original is not None, "No user configuration to repair.")

                cleaned = edit(original, remove=keys)

                def verify():
                    nonlocal config, policy
                    remaining, config, policy = settings(cli, cwd, home)
                    require(not remaining, "Ignored settings remain after cleanup.")

                commit(path, original, cleaned, verify)
                print("PASS - removed confirmed ignored keys and rechecked CLI configuration.")
                original = cleaned
            elif not keys:
                print("No confirmed ignored target keys reported by this CLI.")
            elif not args.repair_config:
                print("Settings preserved. Review shared client usage before --repair-config.")

            help_text = run(cli, cwd, "sandbox", "--help")
            require(
                help_text.returncode == 0
                and b"--include-managed-config" in help_text.stdout
                and b"--permission-profile" in help_text.stdout,
                "Managed profile probes unsupported by this CLI.",
            )
            require(policy.get("allowLocal") is not False, "Local execution prohibited by policy.")
            listing = run(cli, cwd, "features", "list")
            for row in listing.stdout.splitlines():
                fields = row.split()
                if fields[:1] in ([b"prefer_mxc"], [b"compress_skill_paths"]) and fields[1:] == [
                    b"under",
                    b"development",
                    b"true",
                ]:
                    print("INFO - enabled feature under development:", fields[0].decode())
            require(snapshot(path) == original, "Configuration changed. Rerun diagnostics.")
            if not probe(cli):
                print("WARN - read-only provisioning unavailable. Checking MXC compatibility.")
                recover(cli, cwd, path, original, config, policy, args.prefer_mxc, listing)
            else:
                print("PASS - current sandbox works. Preserved sandbox selection.")
        print("PASS - CLI marker read, denied overwrite and creation, and workspace write verified.")
        return 0
    except DiagnosticError as error:
        print("INCOMPLETE -", error)
    except (OSError, ValueError, KeyError, TypeError, AttributeError, IndexError, subprocess.SubprocessError):
        print(
            "INCOMPLETE - check CLI support, managed policy, TOML syntax and file access. Review any recovery copy."
        )
    return 1
