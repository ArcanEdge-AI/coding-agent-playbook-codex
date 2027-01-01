"""Read-only evidence for repository engineering assessments. Never run target commands."""
import argparse
import fnmatch
import json
import os
from pathlib import Path, PurePosixPath
import posixpath
import re
import stat
import subprocess

CHECKS = (
    "lint_variants", "rule_enforcement", "staged_protection", "untracked_inputs",
    "broad_exclusions", "environment_relaxation", "acceptance_drift", "unreferenced_controls",
)
SKIP = {".git", ".venv", "venv", ".next", ".dart_tool", ".cache", ".codex", "output",
        "test-results", "logs", "build", "dist", "vendor", "node_modules", "target",
        "coverage", "__pycache__", "Pods", ".gradle", ".idea"}
EXT = (".ts", ".tsx", ".js", ".jsx", ".mjs", ".cjs", ".mts", ".cts", ".dart", ".py")
CONTROL = re.compile(r"^(?:lint|check|validate|verify|type-?check|format:check|preflight)(?:$|[:-])")
CALL = re.compile(r"\b(?:npm\s+(?:run(?:-script)?\s+|(?=test\b|start\b))|"
                  r"(?:pnpm|yarn|bun)\s+(?:run\s+)?)([\w:.-]+)")
LINT = re.compile(r"(?:^|[\s/\\])(?:eslint(?:\.js|\.cmd)?|ruff\s+check|biome\s+(?:check|lint))(?=\s|$)")
IMPORT = re.compile(r"""(?:\bfrom\s*|\b(?:import|require)\s*\(?\s*|\b(?:export|part)\s+)['"]([^'"\n]+)['"]""")
FIELD = r"""(?:^|[{,])\s*['"]?([@\w/-]+)['"]?\s*:\s*"""
RULE = re.compile(FIELD + r"""\[?\s*(?:['"](warn|error|off)['"]|([012])(?=\s*(?:[,}\]]|$)))""")
ENV = re.compile(r"process\.env\.([A-Za-z_]\w*)")
LIMIT = 2_000_000


def git(root, *args):
    env = {k: v for k, v in os.environ.items() if not k.upper().startswith("GIT_")}
    try:
        return subprocess.check_output(
            ["git", "--no-optional-locks", "-c", "core.fsmonitor=false",
             "-c", "core.untrackedCache=false", *args], cwd=root, env=env,
            stderr=subprocess.DEVNULL, timeout=30)
    except (OSError, subprocess.SubprocessError):
        return None


def linked(p):
    s = p.lstat()
    return stat.S_ISLNK(s.st_mode) or bool(getattr(s, "st_file_attributes", 0) & 1024)


def eligible(path):
    return not any(x in SKIP or x.startswith(".env") for x in path.split("/"))


def files(root, gaps):
    pending = [root]
    while pending:
        folder = pending.pop()
        try:
            for p in sorted(folder.iterdir()):
                if not eligible(p.name) or p.name.lower() in {"secrets.json", "credentials.json"}:
                    continue
                if linked(p):
                    gaps.add("linked paths skipped")
                elif p.is_dir():
                    pending.append(p)
                elif p.is_file():
                    yield p.relative_to(root).as_posix()
        except OSError:
            gaps.add("incomplete directory traversal")


def read(p, gaps):
    try:
        if p.stat().st_size > LIMIT:
            gaps.add("oversize inputs skipped")
            return ""
        return p.read_text(encoding="utf-8-sig")
    except (UnicodeError, OSError):
        gaps.add("unreadable inputs skipped")
        return ""


def data(p, gaps):
    try:
        source = read(p, gaps)
        if p.name.startswith("tsconfig"):
            source = re.sub(r"(?m)^\s*//.*$", "", source)
            source = re.sub(r",\s*(?=[}\]])", "", source)
        value = json.loads(source)
        if isinstance(value, dict):
            return value
    except (ValueError, RecursionError):
        pass
    gaps.add("unsupported manifest syntax in " + p.name)
    return {}


def hook_check(root, active_git, gaps):
    if not active_git:
        return {"status": "unknown", "reason": "no confirmed Git root"}, ""
    location = git(root, "rev-parse", "--git-path", "hooks/pre-commit")
    if not location:
        return {"status": "unknown"}, ""
    path = Path(os.path.abspath(root / os.fsdecode(location.rstrip(b"\r\n"))))
    if not path.is_relative_to(root):
        return {"status": "unknown", "reason": "external hook location"}, ""
    try:
        parent = root
        for part in path.relative_to(root).parts:
            parent = parent / part
            if linked(parent):
                return {"status": "unknown", "reason": "linked hook location"}, ""
    except FileNotFoundError:
        return {"status": "missing", "reason": "no effective Git pre-commit file"}, ""
    except OSError:
        return {"status": "unknown"}, ""
    if not path.is_file():
        return {"status": "unknown"}, ""
    body = read(path, gaps)
    lines = "\n".join(l for l in body.splitlines() if not l.lstrip().startswith(("#", "rem ")))
    staged = re.search(r"lint-staged|--(?:cached|staged)\b|git\s+(?:show|cat-file)\s+['\"]?:|"
                       r"lefthook|pre_commit|pre-commit\s+run", lines)
    state = "staged signal" if staged else "staged protection unverified"
    if not os.access(path, os.X_OK) or not lines.strip():
        state = "inactive or empty"
    return {"status": state, "path": path.relative_to(root).as_posix()}, lines


def dependencies(root, paths, pending, gaps):
    aliases, dart = {}, {}
    for path in sorted(paths, key=lambda p: (-p.count("/"), p)):
        name = PurePosixPath(path).name
        base = posixpath.dirname(path)
        if name == "tsconfig.json":
            opts = data(root / path, gaps).get("compilerOptions", {})
            if isinstance(opts, dict) and isinstance(opts.get("paths"), dict):
                aliases[base] = (str(opts.get("baseUrl", ".")), opts["paths"])
        if name == "pubspec.yaml":
            m = re.search(r"(?m)^name:\s*([\w-]+)", read(root / path, gaps))
            if m:
                dart[base] = m[1]
    candidates = {p for p in pending if p.endswith(EXT + (".sql", ".json"))}
    edges = []
    if candidates:
        for path in sorted(paths - pending):
            if not path.endswith(EXT):
                continue
            base = posixpath.dirname(path)
            source = read(root / path, gaps)
            for n, line in enumerate(source.splitlines(), 1):
                if line.lstrip().startswith(("//", "#", "*", "/*")):
                    continue
                refs = []
                for ref in IMPORT.findall(line):
                    if ref.startswith(("./", "../")):
                        refs.append(posixpath.join(base, ref))
                    for directory, name in dart.items():
                        prefix = "package:" + name + "/"
                        if ref.startswith(prefix) and (not directory or path.startswith(directory + "/")):
                            refs.append(posixpath.join(directory, "lib", ref[len(prefix):]))
                    for directory, (url, mappings) in aliases.items():
                        if directory and not path.startswith(directory + "/"):
                            continue
                        for key, targets in mappings.items():
                            if not isinstance(targets, list):
                                continue
                            if key == ref or (key.endswith("*") and ref.startswith(key[:-1])):
                                refs.extend(posixpath.join(directory, url, t.replace("*", ref[len(key)-1:]))
                                            for t in targets if isinstance(t, str))
                if path.endswith(".py"):
                    m = re.match(r"\s*(?:import|from)\s+([\w.]+)", line)
                    if m:
                        module = m[1].replace(".", "/")
                        refs.extend([module, posixpath.join(base, module.lstrip("/"))])
                for stem in sorted({posixpath.normpath(ref) for ref in refs}):
                    choices = [stem, *(stem + x for x in EXT), *(stem + "/index" + x for x in EXT)]
                    if stem.endswith(".js"):
                        choices.extend([stem[:-3] + ".ts", stem[:-3] + ".tsx"])
                    hit = next((p for p in choices if p in paths), None)
                    if hit in candidates:
                        edges.append({"source": path, "line": n, "target": hit})
    return {"references": edges, "review": sorted(candidates - {e["target"] for e in edges})}


def closure(graph, starts):
    seen, todo = set(), list(starts)
    while todo:
        item = todo.pop()
        if item not in seen:
            seen.add(item)
            todo.extend(graph.get(item, ()))
    return seen


def lint_commands(command):
    chain = []
    start = 0
    for match in re.finditer(r'''"(?:[^"\\]|\\.)*"|'[^']*'|&&|\|\||[;\n]''', command):
        if match[0][0] in "\"'":
            continue
        chain.append(command[start:match.start()])
        start = match.end()
        if match[0] == "&&":
            continue
        suppressed = match[0] == "||" and re.match(r"\s*true(?=\s|[;&|]|$)", command[start:])
        for part in chain:
            yield part, bool(suppressed)
        chain.clear()
    for part in chain:
        yield part, False
    yield command[start:], False


def lint_signature(cmd):
    m = LINT.search(cmd)
    if not m:
        return None
    args = cmd[m.end():]
    cap = re.search(r"--max-warnings(?:=|\s+)(-?\d+)", args)
    budget = int(cap[1]) if cap else -1
    config = re.search(r"(?:--config|-c)(?:=|\s+)([\w./-]+)", args)
    targets = re.sub(r"(?:--max-warnings|--cache-location|--config|-c|--format)(?:=|\s+)\S+", "", args)
    words = (w.strip("'\"") for w in re.findall(r'''("[^"]*"|'[^']*'|\S+)''', targets))
    scope = sorted(w for w in words if re.fullmatch(r"[\w./*{}? -]+", w)
                   and not w.startswith(("-", "/")) and ".." not in w and not w.isnumeric())
    return {"tool": m[0].strip(" /\\").split(".")[0], "maxWarnings": budget,
            "scope": scope, "config": config[1] if config and not config[1].startswith("/") else "default",
            "quiet": "--quiet" in args}


def exclusions(pattern, sources):
    patterns = [pattern.removeprefix("./")]
    for group in re.findall(r"\{([^{}]+)\}", pattern):
        patterns = [p.replace("{" + group + "}", x) for p in patterns for x in group.split(",")][:40]
    def matches(pat, path):
        parts = path.split("/")
        positions = {0}
        for piece in pat.split("/"):
            if not positions:
                break
            if piece == "**":
                positions = set(range(min(positions), len(parts) + 1))
            else:
                positions = {i + 1 for i in positions if i < len(parts) and fnmatch.fnmatchcase(parts[i], piece)}
        return len(parts) in positions
    return sum(any(matches(p, path) for p in patterns) for path in sources)


def rule_context(line, start, end, depth):
    for token in re.finditer(r"""(?:^|[{,])\s*['"]?rules['"]?\s*:\s*\{|[{}]""", line[start:end]):
        if token[0] == "}":
            depth = max(0, depth - 1)
        elif token[0] != "{":
            depth = 1
        elif depth:
            depth += 1
    return end, depth


def configuration(path, text, sources, result, disabled):
    lines = text.splitlines()
    predicates = {}
    for m in re.finditer(r"(?:const|let|var)\s+(\w+)\s*=\s*([^;]{1,400});", text):
        keys = ENV.findall(m[2])
        if keys:
            predicates[m[1]] = sorted(set(keys))
    group, depth, ignore = [], 0, False
    rules_depth = 0
    for n, line in enumerate(lines, 1):
        if line.lstrip().startswith(("//", "#", "*")):
            continue
        at = {"file": path, "line": n}
        if re.search(r"\b(?:ignores|exclude|ignorePatterns)\s*['\"]?\s*:\s*\[", line):
            ignore = True
        if ignore:
            for pat in re.findall(r"""['"]([^'"]+)['"]""", line.split("]", 1)[0]):
                if pat.startswith("!") or "*" not in pat or not re.search(r"test|spec|scripts|config|src/|lib/|app/|tools|^\*\*/\*\.[jt]sx?$", pat):
                    continue
                count = exclusions(pat, sources)
                if count:
                    result[CHECKS[4]].append(dict(at, pattern=pat, matchingFiles=count))
            if "]" in line:
                ignore = False
        test = re.search(r"(\w+)\s*&&\s*\{", line)
        direct = re.search(r"process\.env\.(\w+)[^;]*&&\s*\{", line)
        if direct:
            group, depth = [direct[1]], 0
        if test and test[1] in predicates:
            group, depth = predicates[test[1]], 0
        cursor = 0
        for rule in RULE.finditer(line):
            level = rule[2]
            if rule[3]:
                cursor, rules_depth = rule_context(line, cursor, rule.start(1), rules_depth)
                if rules_depth != 1:
                    continue
                level = ("off", "warn", "error")[int(rule[3])]
            if level == "off":
                disabled.append(dict(at, rule=rule[1]))
            if level == "warn":
                result[CHECKS[1]].append(dict(at, rule=rule[1], level=level))
            if group and level in ("warn", "off"):
                result[CHECKS[5]].append(dict(at, rule=rule[1], level=level, variables=group))
        _, rules_depth = rule_context(line, cursor, len(line), rules_depth)
        if "?" in line:
            names = set(ENV.findall(line))
            for k, v in predicates.items():
                if re.search(r"\b" + re.escape(k) + r"\b", line):
                    names.update(v)
            fields = list(re.finditer(FIELD, line.split("?", 1)[0]))
            field = fields[-1] if fields else None
            if not field and n > 1:
                field = re.match(r"""\s*['"]?([@\w/-]+)['"]?\s*:""", lines[n-2])
            if field and names and re.search(r"""['"](?:off|warn)['"]""", line):
                result[CHECKS[5]].append(dict(at, rule=field[1],
                                              variables=sorted(names), level="conditional"))
        if group:
            depth += line.count("{") - line.count("}")
            if depth <= 0:
                group = []


def component(root, manifest, paths, hook, gaps, entry):
    base = posixpath.dirname(manifest)
    prefix = base + "/" if base else ""
    paths = {p[len(prefix):] for p in paths if p.startswith(prefix)}
    make = manifest.endswith("Makefile")
    if make:
        scripts = {}
        target = None
        for line in read(root / manifest, gaps).splitlines():
            if line.startswith("\t") and target:
                scripts[target] += " && " + line[1:].lstrip("@-")
            elif line and not line.startswith(("#", "\t")):
                match = re.match(r"^([\w.-]+):\s*([^#]*)", line)
                target = match[1] if match else None
                if target:
                    scripts[target] = " ".join("make " + x for x in match[2].split())
    else:
        scripts = data(root / manifest, gaps).get("scripts", {})
    if not isinstance(scripts, dict) or not all(isinstance(v, str) for v in scripts.values()):
        gaps.add("invalid scripts")
        scripts = {}
    result = {CHECKS[i]: [] for i in (0, 1, 4, 5, 6, 7)}
    call = re.compile(r"(?:\bmake|\$\(MAKE\))\s+([\w.-]+)") if make else CALL
    calls = {k: set(call.findall(v)) & scripts.keys() for k, v in scripts.items()}
    referenced = set(call.findall(hook)) if not base else set()
    workflow = set()
    for p in sorted(paths):
        if (p.startswith(".github/workflows/") and p.endswith((".yml", ".yaml"))) or p in (
                "Makefile", "Jenkinsfile", ".gitlab-ci.yml", "lefthook.yml", ".husky/pre-commit",
                ".husky/pre-push", ".husky/pre-commit.sh"):
            text = read(root / prefix / p, gaps)
            names = set(call.findall("\n".join(l for l in text.splitlines() if not l.lstrip().startswith("#"))))
            referenced.update(names)
            if "workflow" in p or p == ".gitlab-ci.yml":
                workflow.update(names)
    roots = {entry} if entry else {k for k in ("validate", "ci", "check", "verify") if k in scripts}
    if not roots:
        roots = workflow & scripts.keys()
    if entry and entry not in scripts:
        gaps.add("requested entry missing in " + manifest)
    for k in (() if make else calls):
        for phase in ("pre", "post"):
            if phase + k in scripts:
                calls[k].add(phase + k)
    active = closure(calls, roots)
    controls = {k for k in scripts if CONTROL.match(k)}
    lint = {}
    disabled = []
    configs = [p for p in paths if "/" not in p and re.fullmatch(r"eslint\.config\.[cm]?[jt]s", p)]
    owners = {}
    last_lint = {}
    for k, script in scripts.items():
        index = 0
        for cmd, suppressed in lint_commands(script):
            signature = lint_signature(cmd)
            if not signature or "--fix" in cmd:
                continue
            if signature["tool"] == "eslint" and len(configs) == 1:
                if signature["config"] == "default":
                    signature["config"] = configs[0]
                signature["config"] = signature["config"].removeprefix("./")
            signature["environmentKeys"] = sorted(set(re.findall(r"\b([A-Z_][A-Z0-9_]+)=", cmd)))
            index += 1
            key = k if index == 1 else f"{k}#{index}"
            while key != k and (key in scripts or key in lint):
                key += "#"
            if suppressed:
                signature["failureSuppressed"] = True
                if k in active:
                    result[CHECKS[6]].append({"entry": key, "failureSuppressed": True})
            owners[key] = k
            last_lint[k] = key
            lint[key] = signature
    if len({json.dumps(v, sort_keys=True) for v in lint.values()}) > 1:
        result[CHECKS[0]] = [{"script": k, **v} for k, v in sorted(lint.items())]
    incoming = referenced | roots | {k for targets in calls.values() for k in targets}
    result[CHECKS[7]] = sorted(k for k in controls - incoming if not k.endswith(":fix"))
    sources = [p for p in paths if p.endswith(EXT) and not p.endswith((".dart", ".py"))]
    for p in sorted(paths):
        if "/" not in p and re.fullmatch(r"(?:eslint\.config\.[cm]?[jt]s|\.eslintrc\..+|tsconfig[^/]*\.json)", p):
            configuration(prefix + p, read(root / prefix / p, gaps), sources, result, disabled)
    acceptance = {k: v for k, v in lint.items() if owners[k] in active}
    budgets = {k: {v["maxWarnings"]} if owners[k] in roots else set() for k, v in acceptance.items()}
    for caller in sorted(active & scripts.keys()):
        for match in call.finditer(scripts[caller]):
            key = last_lint.get(match[1], match[1])
            tail = re.split(r"&&|\|\||;", scripts[caller][match.end():], maxsplit=1)[0]
            if key in acceptance and "--max-warnings" not in tail:
                budgets[key].add(acceptance[key]["maxWarnings"])
            elif key in acceptance:
                cap = re.search(r"--max-warnings(?:=|\s+)(-?\d+)", tail)
                if cap:
                    budgets[key].add(int(cap[1]))
                else:
                    gaps.add("dynamic warning budget in " + caller)
                    budgets[key].add(-1)
    for key, values in budgets.items():
        if len(values) == 1:
            acceptance[key] = dict(acceptance[key], maxWarnings=next(iter(values)))
        elif values:
            gaps.add("multiple warning budgets for " + key)
            acceptance[key] = dict(acceptance[key], maxWarnings=None)
    if not any(v["tool"] == "eslint" and (v["maxWarnings"] != 0 or v["quiet"] or v.get("failureSuppressed"))
               for v in acceptance.values()):
        result[CHECKS[1]] = []
    if roots and any(v["tool"] == "eslint" for v in lint.values()) and not any(
            v["tool"] == "eslint" for v in acceptance.values()):
        result[CHECKS[1]].append({"reason": "no recognized ESLint invocation on selected path"})
    for name, sig in acceptance.items():
        for alt, other in lint.items():
            if sig["tool"] == other["tool"] and sig != other:
                differs = [k for k in dict.fromkeys([*sig, *other]) if sig.get(k) != other.get(k)]
                result[CHECKS[6]].append({"entry": name, "alternative": alt, "differs": differs})
    if roots and "format:check" in scripts and "format:check" not in active:
        result[CHECKS[6]].append({"outsideSelectedPath": "format:check"})
    if "lint" in active and not acceptance:
        gaps.add("unresolved lint wrapper in " + manifest)
    documented = set()
    for doc in ("AGENTS.md", "LOCAL_VALIDATION.md", "README.md", "CONTRIBUTING.md"):
        if doc in paths:
            text = read(root / prefix / doc, gaps)
            documented.update(call.findall(text))
            documented.update(re.findall(r"`([\w:.-]+)`", text))
    manual = sorted(documented & set(result[CHECKS[7]]))
    result[CHECKS[7]] = sorted(set(result[CHECKS[7]]) - documented)
    for row in result[CHECKS[5]]:
        row["scripts"] = sorted(k for k, v in scripts.items()
                                if any(re.search(r"\b" + name + "=", v) for name in row["variables"]))
    pins = []
    for path in sorted(paths):
        if re.fullmatch(r"(?:[\w.-]+/)*(?:policy|pins|checksums)[.-][\w.-]+", path, re.I):
            for line in read(root / prefix / path, gaps).splitlines():
                if re.search(r"\b[a-fA-F0-9]{64}\b", line):
                    pins.extend({"source": path, "target": c} for c in configs if c in line)
    for key in sorted(active & scripts.keys()):
        if not calls[key] and key not in lint and CONTROL.match(key):
            gaps.add("verify terminal control in " + manifest + " " + key)
    consumers = {"calls": {k: sorted(v) for k, v in calls.items() if v},
                 "referenced": sorted(referenced & scripts.keys()),
                 "implicitCandidates": sorted(configs), "pinCandidates": pins}
    return {"disabledCandidates": sorted(disabled, key=lambda row: (row["file"], row["line"])), "consumers": consumers, "manifest": manifest, "reachableScripts": sorted(active & scripts.keys()), "roots": sorted(roots), "workflowReferences": sorted(workflow & scripts.keys()),
            "documentedOnly": manual, "lintOnPath": acceptance, "checks": result}


def audit(root, entry):
    gaps = set()
    paths = set(files(root, gaps))
    active_git = git(root, "rev-parse", "--show-prefix") in (b"\n", b"\r\n")
    hook, body = hook_check(root, active_git, gaps)
    if active_git:
        tracked = git(root, "ls-files", "-cz")
        others = git(root, "ls-files", "-oz", "--exclude-standard")
    if active_git and tracked is not None and others is not None:
        pending = {os.fsdecode(s) for s in others.split(b"\0") if s} & paths
        indexed = {os.fsdecode(s) for s in tracked.split(b"\0") if s} & paths
        deps = dependencies(root, indexed | pending, pending, gaps)
        paths = indexed | pending
    else:
        deps = {"status": "unknown"}
        gaps.add("Git index unavailable or target is not repository root")
    manifests = sorted(p for p in paths if PurePosixPath(p).name in ("package.json", "Makefile"))
    components = [component(root, p, paths, body, gaps, entry) for p in manifests]
    if not manifests:
        gaps.add("script checks unknown without a supported package manifest")
    return {"schema": 1, "mode": "static", "skippedDirectoryNames": sorted(SKIP),
             "checks": {CHECKS[2]: hook, CHECKS[3]: deps},
            "components": components, "limitations": sorted(gaps)}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("root", type=Path)
    parser.add_argument("--entry", help="Select a package validation script")
    args = parser.parse_args()
    directory = Path(os.path.abspath(args.root))
    if not directory.is_dir() or any(linked(p) for p in [directory, *directory.parents]):
        parser.error("Supply an ordinary directory without links")
    print(json.dumps(audit(directory, args.entry), sort_keys=True))
