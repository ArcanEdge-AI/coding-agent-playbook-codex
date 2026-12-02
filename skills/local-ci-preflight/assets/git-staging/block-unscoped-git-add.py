"""Deny direct, pathless bulk staging in a Codex PreToolUse hook."""

import json
import re
import sys


def main() -> None:
    event = json.load(sys.stdin)
    command = event.get("tool_input", {}).get("command")
    if not isinstance(command, str):
        return
    if re.fullmatch(r"git(?:\.exe)?[ \t]+add[ \t]+(?:-A|--all)", command.strip()):
        print(json.dumps({"hookSpecificOutput": {
            "hookEventName": "PreToolUse",
            "permissionDecision": "deny",
            "permissionDecisionReason": (
                "Unscoped Git staging blocked. Stage reviewed files with git add -- <paths>."
            ),
        }}))


if __name__ == "__main__":
    main()
