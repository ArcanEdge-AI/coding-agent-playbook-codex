"""Repository boundary checks. Python 3.10+. No project imports in inspect mode."""
import argparse
import ast
from collections import Counter
import io
import json
from pathlib import Path
import re
import shlex
import shutil
import subprocess
import sys
import tempfile
import tokenize

ROOT = Path.cwd()
HOME = ROOT / ".quality"
POLICY = HOME / "policy.json"
CI = ROOT / ".github/workflows/boundaries.yml"
STACKS = {
    "python": {".py", ".pyi"}, "web": {".ts", ".js", ".tsx", ".jsx", ".mjs", ".cjs", ".mts", ".cts"},
    "go": {".go"}, "dotnet": {".cs", ".csproj"}, "rust": {".rs"}, "jvm": {".java", ".kt"},
    "swift": {".swift"}, "lua": {".lua"}, "infra": {".tf", ".bicep"},
}
SKIP = {".git", ".quality", ".venv", "node_modules", "__pycache__", "vendor", "target"}
SUPPRESS = re.compile(r"^(?:noqa\b|type:\s*ignore|pyright:\s*ignore|ruff:\s*noqa|"
                      r"eslint-disable|@ts-(?:ignore|nocheck|expect-error)|nolint\b|"
                      r"fmt:\s*(?:off|skip)|prettier-ignore)", re.I)


def files():
    import os
    for base, dirs, names in os.walk(".", onerror=lambda e: fail(str(e))):
        dirs[:] = sorted(d for d in dirs if d not in SKIP)
        for name in dirs + sorted(names):
            path = Path(base, name)
            if path.is_symlink():
                fail(f"Review linked path before adoption: {path}")
            if name in names:
                yield path


def fail(reason):
    raise ValueError(reason)


def python_rules(path):
    with tokenize.open(path) as stream:
        source = stream.read()
    tree = ast.parse(source, filename=str(path))
    compile(tree, str(path), "exec")
    scope = []
    events = []

    class Imports(ast.NodeVisitor):
        def visit_FunctionDef(self, node):
            scope.append(node.name)
            self.generic_visit(node)
            scope.pop()

        visit_ClassDef = visit_AsyncFunctionDef = visit_FunctionDef

        def visit_Import(self, node):
            for alias in node.names:
                events.append((node.lineno, "import", alias.name.replace(".", "/"),
                               ".".join(scope) + ":" + ast.unparse(node)))

        def visit_ImportFrom(self, node):
            parts = list(path.parent.parts)
            if node.level:
                parts = parts[:len(parts) - node.level + 1]
            else:
                parts = []
            if node.module:
                parts += node.module.split(".")
            for alias in node.names:
                events.append((node.lineno, "import", "/".join(parts + [alias.name]),
                               ".".join(scope) + ":" + ast.unparse(node)))

    Imports().visit(tree)
    for tok in tokenize.generate_tokens(io.StringIO(source).readline):
        if tok.type == tokenize.COMMENT:
            events.append((tok.start[0], "comment", tok.string[1:].strip(), tok.line.strip()))
    return events


def scan(policy):
    found = Counter()
    locations = {}
    def record(path, line, kind, context):
        key = f"{path.as_posix()} | {kind} | {context}"
        found[key] += 1
        locations[key] = line

    sources = [p for p in files() if p.suffix in STACKS[policy["stack"]]]
    if not sources:
        fail("No matching sources. Check stack and working directory.")
    if not any(policy["core"] in p.parent.parts for p in sources):
        fail("No sources under the configured core directory")
    if policy["stack"] == "python":
        data = {p: python_rules(p) for p in sources}
    else:
        tool = Path(__file__).with_name("imports." + ("cjs" if policy["stack"] == "web" else "go"))
        cmd = ["node", str(tool)] if policy["stack"] == "web" else ["go", "run", str(tool)]
        rows = json.loads(subprocess.check_output(cmd, input=json.dumps([str(p) for p in sources]), text=True))
        data = {p: rows[str(p)] or [] for p in sources}
    for path, events in data.items():
        for line, kind, target, context in events:
            if kind == "comment" and SUPPRESS.match(target):
                record(path, line, "suppression", context)
            if kind == "import" and policy["core"] in path.parent.parts:
                segments = target.split("/")
                if any(x in policy["deny"] for x in segments):
                    record(path, line, f"forbidden dependency {target}", context)
    return found, locations


def write(policy):
    with tempfile.NamedTemporaryFile("w", dir=HOME, delete=False, encoding="utf8") as out:
        json.dump(policy, out, indent=2, sort_keys=True)
        out.write("\n")
    Path(out.name).replace(POLICY)


def verify(policy, ratchet=False):
    found, locations = scan(policy)
    old = Counter(policy["baseline"])
    new = found - old
    for key, count in new.items():
        print(f"NEW x{count} at line {locations[key]}: {key}", file=sys.stderr)
    print(f"Architecture and suppression scan: {sum(new.values())} new, {sum((found & old).values())} historical")
    failed = bool(new)
    for cmd in policy["gates"]:
        print("Checking", shlex.join(cmd), flush=True)
        if subprocess.run(cmd).returncode:
            failed = True
    if failed:
        return 1
    if old != found:
        if ratchet:
            policy["baseline"] = found
            write(policy)
        else:
            print("Resolved debt. Run the ratchet command to retire entries before delivery.")
            return 1
    return 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="mode", required=True)
    for action in ("inspect", "check", "ratchet"):
        sub.add_parser(action)
    for action in ("init", "adopt"):
        p = sub.add_parser(action)
        p.add_argument("--stack", choices=("python", "web", "go"), required=True)
        p.add_argument("--core", required=True)
        p.add_argument("--deny", action="append", required=True)
        p.add_argument("--gate", action="append", default=[])
        p.add_argument("--github", action="store_true")
        p.add_argument("--manual-only", action="store_true",
                       help="Install checker only for custom integrations. Leaves public wiring and proof to the caller.")
    args = parser.parse_args()
    if args.mode == "inspect":
        paths = list(files())
        for stack, suffixes in STACKS.items():
            count = sum(p.suffix in suffixes for p in paths)
            if count:
                print(stack, count, "sources")
        for p in paths:
            if p.name in {"Makefile", "package.json", "tsconfig.json", "pyproject.toml", "go.mod",
                          "ruff.toml", "Cargo.toml", "pom.xml", "build.gradle", "LOCAL_VALIDATION.md"} or ".github/workflows" in p.as_posix():
                print("Review existing control:", p)
        print("Policy present:", POLICY.is_file(), "CI requirement unverified. No commands executed.")
        return 0
    if HOME.is_symlink() or POLICY.is_symlink():
        fail("Refusing linked policy files")
    if args.mode in {"check", "ratchet"}:
        if Path(__file__).resolve() != HOME / "check.py":
            fail("Run python3 .quality/check.py from the project root")
        return verify(json.loads(POLICY.read_text(encoding="utf8")), args.mode == "ratchet")
    if not args.manual_only:
        fail("Use scripts/bootstrap.py apply --run with --entry and trusted prerequisites for managed setup. "
             "For custom integrations only, --manual-only installs a checker without public verification.")
    if not all(re.fullmatch(r"[\w-]+", part) for part in [args.core, *args.deny]):
        fail("Use directory or import segments for --core and --deny")
    if args.core in args.deny:
        fail("Core cannot deny itself")
    gates = [shlex.split(g) for g in args.gate]
    if not all(gates):
        fail("Empty gate")
    policy = dict(stack=args.stack, core=args.core, deny=sorted(set(args.deny)), gates=gates)
    if HOME.exists():
        if not POLICY.is_file() or not (HOME / "check.py").is_file():
            fail("Existing .quality is not an installed check. Review it manually.")
        saved = json.loads(POLICY.read_text(encoding="utf8"))
        if any(saved.get(k) != v for k, v in policy.items()) or (args.github and not CI.exists()):
            fail("Policy differs. Review manually. Existing controls unchanged.")
        print("Existing policy preserved. Run python3 .quality/check.py check")
        return 0
    if args.github and (args.stack == "web" or (ROOT / ".github/workflows").exists()
                        or any(p.is_symlink() for p in CI.parents)):
        fail("Use the existing workflow or add the check after the project's dependency setup")
    found, places = scan(policy)
    for key in found:
        print(f"Line {places[key]}: {key}")
    if found and args.mode == "init":
        fail("Fresh projects must start clean. No policy written.")
    policy["baseline"] = found
    with tempfile.TemporaryDirectory(dir=ROOT) as temp:
        staged = Path(temp) / "controls"
        staged.mkdir()
        shutil.copyfile(__file__, staged / "check.py")
        if args.stack != "python":
            helper = "imports.cjs" if args.stack == "web" else "imports.go"
            shutil.copyfile(Path(__file__).with_name(helper), staged / helper)
        (staged / "policy.json").write_text(json.dumps(policy, indent=2, sort_keys=True) + "\n", encoding="utf8")
        staged.rename(HOME)
    if args.github:
        CI.parent.mkdir(parents=True, exist_ok=True)
        with CI.open("x", encoding="utf8") as out:
            out.write("""name: Project boundaries
on: [push, pull_request]
permissions:
  contents: read
jobs:
  boundaries:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
        with:
          persist-credentials: false
      - run: python3 .quality/check.py check
""")
    print("Checker installed. Public verification pending. Review .quality/policy.json.")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (ValueError, SyntaxError, OSError, KeyError, subprocess.SubprocessError, tokenize.TokenError) as error:
        sys.exit(f"Cannot establish coverage: {error}")
