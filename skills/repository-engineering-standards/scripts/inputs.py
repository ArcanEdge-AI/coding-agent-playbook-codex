"""Check explicit required paths against local Git inventories without reading blobs."""
import argparse
import json
import os
from pathlib import Path
import stat
import subprocess


def inventory(root, revision):
    index = revision == "index"
    if not index and revision != "HEAD" and not (revision.isascii() and revision.isalnum() and len(revision) in (40, 64) and all(c in "0123456789abcdefABCDEF" for c in revision)):
        raise ValueError("use HEAD or a full object ID")
    args = (["ls-files", "--stage", "-z"] if index else
            ["ls-tree", "-rz", "--full-tree", "--end-of-options", revision])
    files = {}
    env = {k: v for k, v in os.environ.items() if not k.upper().startswith("GIT_")}
    env.update(GIT_NO_LAZY_FETCH="1", GIT_NO_REPLACE_OBJECTS="1")
    cmd = ["git", "--no-optional-locks", "-c", "core.fsmonitor=false"]
    if subprocess.check_output(cmd + ["rev-parse", "--show-prefix"], cwd=root, env=env,
                               timeout=20).strip():
        raise ValueError("root required")
    result = subprocess.check_output(cmd + args, cwd=root, env=env, timeout=30)
    for item in result.split(b"\0"):
        if not item:
            continue
        header, path = item.split(b"\t", 1)
        mode, middle, last = header.split()
        if index and last != b"0":
            raise ValueError("unmerged")
        files[os.fsdecode(path)] = (mode, middle if index else last)
    return files


def check(files, name):
    if name in files:
        return "present" if files[name][0] in (b"100644", b"100755") else "special"
    return "case-mismatch" if any(p.casefold() == name.casefold() for p in files) else "missing"


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("root", type=Path)
    parser.add_argument("paths", nargs="+")
    parser.add_argument("--candidate", default="index")
    parser.add_argument("--base")
    args = parser.parse_args()
    root = args.root.absolute()
    try:
        for p in [*reversed(root.parents), root]:
            info = p.lstat()
            if not stat.S_ISDIR(info.st_mode) or getattr(info, "st_file_attributes", 0) & 1024:
                raise ValueError("ordinary directory required")
        for path in args.paths:
            if (path.startswith("/") or "\\" in path or ":" in path or
                    any(part in ("", ".", "..") or part.lower().startswith(".env")
                        for part in path.split("/"))):
                raise ValueError("relative paths required")
        files = inventory(root, args.candidate)
        report = {"schema": 1, "candidate": args.candidate,
                  "required": {name: check(files, name) for name in args.paths}}
        if args.base:
            old = inventory(root, args.base)
            report.update(base=args.base, changed=sorted(p for p in args.paths if files.get(p) != old.get(p)))
    except (OSError, ValueError, subprocess.SubprocessError):
        parser.error("Cannot establish requested local inventory")
    print(json.dumps(report, sort_keys=True))
    raise SystemExit(int(any(v != "present" for v in report["required"].values())))
