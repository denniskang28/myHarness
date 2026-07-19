#!/usr/bin/env python3
"""Regenerate this repository's .codex/ and .cursor/ trees from plugins/my-harness."""

from __future__ import annotations

import argparse
import shutil
import sys
from pathlib import Path


def repo_root() -> Path:
    return Path(__file__).resolve().parents[1]


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Sync .codex/ and .cursor/ distribution trees from the plugin source."
    )
    parser.add_argument(
        "--runtime",
        choices=("codex", "cursor", "both"),
        default="both",
        help="Which distribution trees to regenerate (default: both).",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Show the bootstrap command without writing files.",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    root = repo_root()
    bootstrap = (
        root
        / "plugins"
        / "my-harness"
        / "skills"
        / "bootstrap-harness"
        / "scripts"
        / "bootstrap_harness.py"
    )
    if not bootstrap.is_file():
        print(f"Bootstrap script missing: {bootstrap}", file=sys.stderr)
        return 1

    # Force-replace generated trees so the repo mirrors the plugin source.
    cmd = [
        sys.executable,
        str(bootstrap),
        "--project-root",
        str(root),
        "--mode",
        "project",
        "--runtime",
        args.runtime,
        "--force",
    ]
    if args.dry_run:
        cmd.append("--dry-run")
        print("Would run:", " ".join(cmd))
        return 0

    # Remove stale generated agent/skill files that are no longer in the source.
    runtimes = ("codex", "cursor") if args.runtime == "both" else (args.runtime,)
    for runtime in runtimes:
        runtime_root = root / f".{runtime}"
        for sub in ("agents", "skills"):
            target = runtime_root / sub
            if target.exists():
                shutil.rmtree(target)

    import subprocess

    completed = subprocess.run(cmd, check=False)
    if completed.returncode != 0:
        return completed.returncode

    print(f"Synced runtime trees for: {', '.join(runtimes)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
