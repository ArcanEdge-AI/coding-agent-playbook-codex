"""List candidate indicators without opening repository files."""
import json
import os
from pathlib import Path
import stat
import sys

SKIP = {".git", ".venv", "node_modules", "vendor", "build", "dist", "target", ".dart_tool", "__pycache__"}
NAMES = {"AGENTS.md", "Makefile", "Dockerfile", "README.md", "Cargo.toml", "go.mod",
         "package.json", "pyproject.toml", "pubspec.yaml", "analysis_options.yaml",
         "requirements.txt", "Gemfile", "pom.xml", "pre-commit", "pre-push", "Jenkinsfile"}
SUFFIX = (".lock", "-lock.json", "-lock.yaml", ".js", ".ts", ".tsx", ".jsx", ".dart",
          ".py", ".sql", ".go", ".rs", ".csproj", ".gradle", ".kt", ".swift", ".java", ".ps1", ".sh")


def inventory(root):
    base = Path(root).absolute()
    pending = [base]
    result = {"indicators": [], "skipped": [], "errors": []}
    result.update(schema=1, mode="metadata", git="unknown", manifests=[], ignored="unknown")
    try:
        for parent in reversed(base.parents):
            info = parent.lstat()
            if stat.S_ISLNK(info.st_mode) or getattr(info, "st_file_attributes", 0) & 1024:
                raise ValueError
        if not stat.S_ISDIR(base.lstat().st_mode):
            raise ValueError
    except (ValueError, OSError):
        result["errors"].append(".")
        pending.clear()
    seen = False
    while pending:
        path = pending.pop()
        rel = path.relative_to(base).as_posix()
        try:
            info = path.lstat()
            if rel == ".git":
                result["git"] = "marker"
            elif rel != ".":
                seen = True
            if stat.S_ISLNK(info.st_mode) or getattr(info, "st_file_attributes", 0) & 1024:
                result["skipped"].append(rel)
            elif stat.S_ISDIR(info.st_mode):
                if path.name in SKIP:
                    result["skipped"].append(rel)
                else:
                    pending.extend(sorted(path.iterdir(), reverse=True))
            elif stat.S_ISREG(info.st_mode):
                name = path.name
                if name in {"Cargo.toml", "go.mod", "package.json", "pyproject.toml", "pubspec.yaml", "pom.xml"} or name.endswith(".csproj"):
                    result["manifests"].append(rel)
                if name.lower().startswith(".env"):
                    continue
                if (name in NAMES or name.endswith(SUFFIX) or ".config." in name
                        or name.startswith(("tsconfig", "lefthook", ".gitlab-ci", ".eslintrc"))
                        or rel.startswith((".github/workflows/", ".husky/"))):
                    result["indicators"].append(rel)
        except OSError:
            result["errors"].append(rel)
    result["state"] = ("incomplete" if result["errors"] or set(result["skipped"]) - {".git"}
                       else "mixed" if len(result["manifests"]) > 1 else "identified"
                       if result["indicators"] else "unknown" if seen else "empty")
    return result


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Supply one repository directory")
    report = inventory(sys.argv[1])
    print(json.dumps(report))
    sys.exit(2 if report["errors"] else 0)
