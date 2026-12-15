"""Install the connected full edition and ask the local Codex CLI to list skills."""
import os
import subprocess
import sys
from pathlib import Path

root = Path(__file__).resolve().parents[1]
home = Path(os.environ.get("CODEX_HOME", Path.home() / ".codex")).expanduser().resolve()


def main():
    if sys.version_info < (3, 8):
        raise RuntimeError("Python 3.8 or newer required")
    if not os.environ.get("CODEX_HOME", "default").strip():
        raise RuntimeError("Empty CODEX_HOME. Unset it or set it to the Codex directory.")
    print("Installing the connected full playbook.", flush=True)
    result = subprocess.run(
        [sys.executable, "-B", str(root / "install/install.py"), "--full", "--verify-skills"],
        check=False,
    )
    if result.returncode:
        raise SystemExit(result.returncode)
    text = (home / "AGENTS.md").read_text(encoding="utf-8")
    full = (root / "custom-instructions/global-coding-agent-instructions.md").read_text(encoding="utf-8").strip()
    minimal = (root / "custom-instructions/minimal-experimental.md").read_text(encoding="utf-8").strip()
    if full not in text or minimal in text:
        raise RuntimeError("Check AGENTS.md for missing full instructions or a pre-existing experimental prompt.")
    print("PASS - full instructions installed. Experimental prompt excluded.", flush=True)
    if (home / "AGENTS.override.md").is_file() and (home / "AGENTS.override.md").read_bytes().strip():
        raise RuntimeError("Existing AGENTS.override.md may supersede the full instructions. Preserved for review.")
    print("PASS - installation and discovery checks complete. Start a new Codex session.")


if __name__ == "__main__":
    try:
        main()
    except RuntimeError as error:
        raise SystemExit(str(error)) from None
    except (OSError, UnicodeError):
        raise SystemExit("Cannot verify the installed files. Check access and encoding.") from None
