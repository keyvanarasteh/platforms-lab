#!/usr/bin/env python3
"""Update scripts/site/status.json from the pull requests in every fork.

The first pull request that adds a student folder for a platform reserves it; a merged one
makes it ready to use. Reservations asked for in the course group are added to "reserved"
by hand and are kept. Required platforms are never reserved. Only platform names are written.
Needs gh. Run it, read the diff, then commit and deploy.
"""
import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STATUS = ROOT / "scripts" / "site" / "status.json"
UPSTREAM = "keyvanarasteh/platforms-lab"
REQUIRED = {"pazar-sepeti", "kapiya-tabak", "serit-cagir"}


def gh(path: str, query: str) -> list[str]:
    run = subprocess.run(["gh", "api", "--paginate", path, "-q", query], capture_output=True, text=True, check=True)
    return run.stdout.split("\n")[:-1]


def merge(status: dict, pulls: list[tuple[bool, list[str]]], known: set[str]) -> dict:
    """pulls: (merged, changed files) of every open or merged pull request."""
    ready, reserved = set(status["ready"]), set(status["reserved"])
    for merged, files in pulls:
        for name in files:
            found = re.match(r"platforms/([a-z0-9-]+)/students/[^/]+/", name)
            if found and found[1] in known - REQUIRED:
                (ready if merged else reserved).add(found[1])
    return {"ready": sorted(ready), "reserved": sorted(reserved - ready)}


def main() -> None:
    pulls = []
    for fork in gh(f"repos/{UPSTREAM}/forks", ".[].full_name"):
        for line in gh(f"repos/{fork}/pulls?state=all", '.[] | select(.state == "open" or .merged_at != null) | "\\(.number) \\(.merged_at != null)"'):
            number, merged = line.split()
            pulls.append((merged == "true", gh(f"repos/{fork}/pulls/{number}/files", ".[].filename")))
    known = {p.name for p in (ROOT / "platforms").iterdir() if p.is_dir()}
    status = merge(json.loads(STATUS.read_text(encoding="utf-8")), pulls, known)
    STATUS.write_text(json.dumps(status, indent=2) + "\n", encoding="utf-8")
    print(f"{len(pulls)} pull requests: {len(status['ready'])} ready, {len(status['reserved'])} reserved")


if __name__ == "__main__":
    main()
