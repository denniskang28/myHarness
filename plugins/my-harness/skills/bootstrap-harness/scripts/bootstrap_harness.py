#!/usr/bin/env python3
"""Install myHarness agents and pipeline-log templates without overwriting by default."""

from __future__ import annotations

import argparse
import json
import shutil
from pathlib import Path


AGENT_FILENAMES = (
    "design-agent.toml",
    "dev-agent.toml",
    "review-agent.toml",
    "story-pipeline-agent.toml",
    "test-agent.toml",
)

PROJECT_TEMPLATE_PATHS = (
    ("docs/run-logs/README.md", "docs/run-logs/README.md"),
    ("docs/run-logs/index.md", "docs/run-logs/index.md"),
)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Install myHarness project agents and run-log templates."
    )
    parser.add_argument(
        "--project-root",
        default=".",
        help="Target repository root for project mode (default: current directory).",
    )
    parser.add_argument(
        "--mode",
        choices=("project", "personal"),
        default="project",
        help="Install project-scoped agents or personal agents (default: project).",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Replace existing target files. Review changes before using this option.",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Report the install plan without writing files.",
    )
    return parser.parse_args()


def plugin_root() -> Path:
    return Path(__file__).resolve().parents[3]


def plugin_version(root: Path) -> str:
    manifest_path = root / ".codex-plugin" / "plugin.json"
    try:
        payload = json.loads(manifest_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return "unknown"
    version = payload.get("version")
    return version if isinstance(version, str) else "unknown"


def install_file(source: Path, destination: Path, force: bool, dry_run: bool) -> str:
    if not source.is_file():
        raise FileNotFoundError(f"Bundled source file is missing: {source}")
    if destination.exists() and not force:
        return f"skipped {destination} (already exists)"
    action = "replace" if destination.exists() else "install"
    if dry_run:
        return f"would {action} {destination}"
    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(source, destination)
    completed_action = "replaced" if action == "replace" else "installed"
    return f"{completed_action} {destination}"


def main() -> None:
    args = parse_args()
    root = plugin_root()
    assets_root = root / "assets"
    project_root = Path(args.project_root).expanduser().resolve()

    if args.mode == "project":
        agent_root = project_root / ".codex" / "agents"
    else:
        agent_root = Path.home() / ".codex" / "agents"

    results: list[str] = []
    for filename in AGENT_FILENAMES:
        results.append(
            install_file(
                assets_root / "agents" / filename,
                agent_root / filename,
                args.force,
                args.dry_run,
            )
        )

    if args.mode == "project":
        for source_relative, target_relative in PROJECT_TEMPLATE_PATHS:
            results.append(
                install_file(
                    assets_root / "templates" / source_relative,
                    project_root / target_relative,
                    args.force,
                    args.dry_run,
                )
            )

    print(f"myHarness {plugin_version(root)} {args.mode} install")
    for result in results:
        print(f"- {result}")
    if args.dry_run:
        print("No files were written.")
    elif args.mode == "project":
        print("Open a new Codex task before using the installed agents.")
    else:
        print("Personal agents installed. Use project mode for shared repository setup.")


if __name__ == "__main__":
    main()
