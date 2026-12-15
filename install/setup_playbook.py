"""Install the bundled full edition and ask the local Codex CLI to list skills."""
import os
from pathlib import Path
import subprocess
import sys

root = Path(__file__).resolve().parents[1]
home = Path(os.environ.get("CODEX_HOME", Path.home() / ".codex")).expanduser().resolve()


def main():
    if sys.version_info < (3, 8):
        raise RuntimeError("Python 3.8 or newer required")
    if not os.environ.get("CODEX_HOME", "default").strip():
        raise RuntimeError("Empty CODEX_HOME. Unset it or set it to the Codex directory.")
    print("Installing full playbook to", home, flush=True)
    subprocess.run([sys.executable, "-B", str(root / "install/install.py"),
                    "--full", "--bundled-skills", "--verify-skills"], check=True)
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
    main()
