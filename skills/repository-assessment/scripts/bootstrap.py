"""Plan, wire and verify a repository boundary through a trusted Python entry point."""

import argparse
import ast
import hashlib
import json
import os
from pathlib import Path
import re
import shlex
import shutil
import subprocess
import sys
import tempfile

import controls

Q = Path(".quality")
CONFIG = {
    "package.json",
    "tsconfig.json",
    "jsconfig.json",
    "go.mod",
    "go.sum",
    "pyproject.toml",
    "ruff.toml",
    "setup.cfg",
    "Makefile",
}
CALL = b"""import subprocess as _boundary_subprocess
import sys as _boundary_sys

_boundary_subprocess.run([_boundary_sys.executable, "-B", ".quality/check.py", "check"], check=True)
"""


def require(condition, message):
    if not condition:
        raise ValueError(message)


def exercise(root, entry, expected=None):
    result = subprocess.run(
        [sys.executable, "-B", str(entry)],
        cwd=root,
        timeout=120,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        check=False,
    )
    log = result.stdout
    if expected:
        evidence = next(
            (s for s in log.splitlines() if s.startswith("NEW x") and expected in s),
            None,
        )
        require(
            result.returncode > 0 and evidence,
            f"Expected {expected}, exit {result.returncode}\n{log}",
        )
        print("Blocked", evidence)
    else:
        require(
            result.returncode == 0
            and "Architecture and suppression scan: 0 new," in log,
            f"Public command failed or omitted checker evidence, exit {result.returncode}\n{log}",
        )
        print("Accepted", entry, "exit 0", log.strip()[:350])


def prove(entry, files, policy, helpers):
    stack = policy["stack"]
    suffix, valid, dependency, directive = {
        "python": (".py", 'label = "# noqa"', "import {}", "# noqa"),
        "web": (
            ".ts",
            'export const label = "// @ts-ignore";',
            'import "{}";',
            "// @ts-ignore",
        ),
        "go": (".go", "", 'import _ "{}"', "//nolint:all"),
    }[stack]
    sources = {p for p in files if p.suffix in controls.STACKS[stack]}
    cores = sorted({d for p in sources for d in p.parents if d.name == policy["core"]})
    exercise(Path.cwd(), entry)
    with tempfile.TemporaryDirectory(prefix="boundary-proof-") as tmp:
        root = Path(tmp)
        extras = {p for p in files if p.name in CONFIG or p.suffix == ".py"}
        for path in sources | extras | {entry, Q / "policy.json", *helpers}:
            dest = root / path
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(path, dest)
        for core in cores:
            prefix = ""
            if stack == "go":
                packages = {
                    name
                    for f in (root / core).glob("*.go")
                    if not f.name.endswith("_test.go")
                    for name in re.findall(r"(?m)^package\s+(\w+)", f.read_text())
                }
                require(len(packages) == 1, "Ambiguous Go package. Verify manually.")
                prefix = "package " + packages.pop() + "\n"
            with tempfile.NamedTemporaryFile(
                dir=root / core, prefix="boundary", suffix=suffix, delete=False
            ) as file:
                probe = Path(file.name)
            relative = probe.relative_to(root).as_posix()
            probe.write_text(prefix + valid + "\n", encoding="utf8")
            exercise(root, entry)
            for name in policy["deny"]:
                probe.write_text(
                    prefix + dependency.format(name) + "\n", encoding="utf8"
                )
                exercise(root, entry, f"{relative} | forbidden dependency {name} |")
            probe.write_text(prefix + directive + "\n", encoding="utf8")
            exercise(root, entry, f"{relative} | suppression |")
            probe.unlink()


def record(entry, data):
    return {"entry": entry.name, "sha256": hashlib.sha256(data).hexdigest()}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=["plan", "apply", "verify"])
    parser.add_argument("--stack", choices=["python", "web", "go"])
    parser.add_argument("--entry", type=Path, required=True)
    parser.add_argument("--core", required=True)
    parser.add_argument("--deny", action="append", required=True)
    parser.add_argument("--gate", action="append", default=[])
    parser.add_argument(
        "--adopt", action="store_true", help="Accept reviewed debt on first install"
    )
    parser.add_argument(
        "--run", action="store_true", help="Exercise trusted checks after apply"
    )
    a = parser.parse_args()
    entry = a.entry
    require(not a.run or a.mode == "apply", "Use --run only with apply")
    require(
        entry.parent == Path(".")
        and entry.suffix == ".py"
        and entry.stem.isidentifier(),
        "Use a root-level Python entry filename",
    )
    require(not Q.is_symlink() and not entry.is_symlink(), "Refusing linked controls")
    files = sorted(controls.files())
    counts = {
        k: sum(p != entry and p.suffix in suffixes for p in files)
        for k, suffixes in controls.STACKS.items()
    }
    detected = {k: v for k, v in counts.items() if v}
    configs = [
        p.as_posix()
        for p in files
        if p.name in CONFIG or p.as_posix().startswith(".github/workflows/")
    ]
    print(
        "Inventory", detected, "configs", configs[:8], "total", len(configs), flush=True
    )
    stack = a.stack or (next(iter(detected)) if len(detected) == 1 else None)
    require(
        stack in ("python", "web", "go") and stack in detected,
        "Mixed or unsupported sources. Review and specify a supported --stack.",
    )
    require(
        all(s.isidentifier() for s in [a.core, *a.deny]) and a.core not in a.deny,
        "Use distinct core and import identifiers",
    )
    require(
        any(
            a.core in p.parent.parts and p.suffix in controls.STACKS[stack]
            for p in files
        ),
        "No matching sources under core directory",
    )
    gates = [shlex.split(g) for g in a.gate]
    require(
        all(
            g
            and all(Path(arg).name != entry.name and ".quality" not in arg for arg in g)
            for g in gates
        ),
        "Use independent subordinate gates only",
    )
    policy = dict(stack=stack, core=a.core, deny=sorted(set(a.deny)), gates=gates)
    helpers = {Q / "check.py": Path(controls.__file__).resolve()}
    if stack != "python":
        helper = "imports.cjs" if stack == "web" else "imports.go"
        helpers[Q / helper] = Path(__file__).with_name(helper)
    receipt = Q / "entry.json"
    managed = Q.exists()
    original = entry.read_bytes() if entry.exists() else b""
    if managed:
        require(
            Q.is_dir()
            and not any(p.is_symlink() for p in Q.iterdir())
            and receipt.is_file(),
            "Unmanaged or linked .quality. Review existing checks manually.",
        )
        require(
            all(
                p.is_file() and p.read_bytes() == src.read_bytes()
                for p, src in helpers.items()
            ),
            "Checker changed. Review manually.",
        )
        saved = json.loads((Q / "policy.json").read_text(encoding="utf8"))
        require(
            {k: v for k, v in saved.items() if k != "baseline"} == policy,
            "Policy differs. Review manually.",
        )
        require(
            json.loads(receipt.read_text()) == record(entry, original)
            and original.endswith(CALL),
            "Public entry changed. Review manually.",
        )
    elif original:
        nodes = ast.parse(original, filename=str(entry)).body
        require(
            nodes
            and all(
                isinstance(n, (ast.Import, ast.ImportFrom))
                or (
                    isinstance(n, ast.Expr)
                    and isinstance(n.value, ast.Constant)
                    and isinstance(n.value.value, str)
                )
                for n in nodes
            )
            and any(isinstance(n, (ast.Import, ast.ImportFrom)) for n in nodes),
            "Custom entry point. Preserve its logic and integrate manually.",
        )
        imports = {
            alias.name
            for node in nodes
            if isinstance(node, ast.Import)
            for alias in node.names
        }
        for gate in gates:
            if re.fullmatch(r"python(?:3(?:\.\d+)?)?(?:\.exe)?", Path(gate[0]).name):
                args = gate[1:]
                if args[:1] == ["-B"]:
                    args = args[1:]
                if len(args) == 1:
                    script = Path(args[0])
                    require(
                        not (
                            script.parent == Path(".")
                            and script.suffix == ".py"
                            and script.stem in imports
                        ),
                        f"Entry already imports {script.stem}. Omit the duplicate --gate or review custom execution manually.",
                    )
    elif not gates:
        raise ValueError("Supply --gate for a new entry to retain existing validation")
    print(
        "Reuse" if managed else "Extend" if original else "Create",
        entry,
        "-> .quality/check.py",
        policy,
        flush=True,
    )
    if a.mode == "plan":
        if stack == "python":
            found, _ = controls.scan(policy)
            print("Current violations", sum(found.values()), list(found)[:6])
        else:
            print("Native parsing deferred until authorized apply")
        return
    require(a.mode != "verify" or managed, "No managed public entry")
    require(
        a.run or a.mode == "verify",
        "Use plan for preview. Apply requires --run and trusted repeatable local commands.",
    )
    if not managed:
        # Leave installation untouched if application prerequisites fail.
        checks = ([[sys.executable, "-B", str(entry)]] if original else []) + gates
        for check in checks:
            result = subprocess.run(
                check, timeout=120, capture_output=True, text=True, check=False
            )
            require(
                result.returncode == 0,
                f"Prerequisite {check} failed ({result.returncode}). Repair and rerun apply --run. No controls installed.\n{(result.stdout + result.stderr)[-700:]}",
            )
        require(
            not entry.is_symlink()
            and (entry.read_bytes() if entry.exists() else b"") == original
            and not Q.exists()
            and not Q.is_symlink(),
            "Inputs changed during checks. Review before setup.",
        )
        cmd = [
            sys.executable,
            "-B",
            str(helpers[Q / "check.py"]),
            "adopt" if a.adopt else "init",
            "--manual-only",
            "--stack",
            stack,
            "--core",
            a.core,
        ]
        for flag, values in (("--deny", a.deny), ("--gate", a.gate)):
            for value in values:
                cmd.extend([flag, value])
        subprocess.run(cmd, check=True)
        require(
            not entry.is_symlink()
            and (entry.read_bytes() if entry.exists() else b"") == original,
            "Entry changed during installation. Review .quality before continuing.",
        )
        wanted = original + (b"\n\n" if original else b"") + CALL
        if entry.exists():
            with tempfile.TemporaryDirectory(dir=".") as tmp:
                staged = Path(tmp) / entry
                staged.write_bytes(wanted)
                shutil.copymode(entry, staged)
                os.replace(staged, entry)
        else:
            with entry.open("xb") as out:
                out.write(wanted)
        receipt.write_text(json.dumps(record(entry, wanted)) + "\n")
    print(
        "Public command: python3 -B",
        entry,
        "debt entries:",
        len(json.loads((Q / "policy.json").read_text(encoding="utf8"))["baseline"]),
        flush=True,
    )
    prove(entry, files, policy, helpers)
    print(
        "Verification complete for this run. Public command and positive and negative probes passed."
    )


if __name__ == "__main__":
    try:
        main()
    except (
        ValueError,
        OSError,
        SyntaxError,
        KeyError,
        subprocess.SubprocessError,
    ) as exc:
        sys.exit(f"Setup incomplete. Review entry and policy before retrying. {exc}")
