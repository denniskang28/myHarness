#!/usr/bin/env python3
"""Install myHarness agents, skills, and pipeline-log templates for Codex and/or Cursor."""

from __future__ import annotations

import argparse
import json
import os
import shutil
import sys
from pathlib import Path

_SCRIPT_DIR = Path(__file__).resolve().parent
if str(_SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(_SCRIPT_DIR))

from render_agents import install_agents


PROJECT_TEMPLATE_PATHS = (
    ("docs/run-logs/README.md", "docs/run-logs/README.md"),
    ("docs/run-logs/index.md", "docs/run-logs/index.md"),
)

AUTO_CODE_TEMPLATE_PATHS = (
    "auto-code/README.md",
    "auto-code/state.schema.yaml",
)

AUTO_CODE_IGNORE_ENTRIES = (
    ".codex/auto-code/runtime-state.yaml",
    ".codex/auto-code/locks/",
    ".codex/auto-code/reconciliation/",
    ".cursor/auto-code/runtime-state.yaml",
    ".cursor/auto-code/locks/",
    ".cursor/auto-code/reconciliation/",
)

RUNTIME_CHOICES = ("codex", "cursor", "both")


def is_plugin_root(path: Path) -> bool:
    return (
        (path / ".codex-plugin" / "plugin.json").is_file()
        and (path / "assets" / "agents").is_dir()
        and (path / "skills").is_dir()
    )


def plugin_root() -> Path:
    """Locate the canonical plugins/my-harness directory.

    Resolution order:
    1. MYHARNESS_PLUGIN_ROOT
    2. Walk up from this script for a plugin root
    3. Walk up for <repo>/plugins/my-harness (distribution checkout)
    """
    env = os.environ.get("MYHARNESS_PLUGIN_ROOT", "").strip()
    if env:
        root = Path(env).expanduser().resolve()
        if is_plugin_root(root):
            return root
        raise FileNotFoundError(
            f"MYHARNESS_PLUGIN_ROOT={env!r} is not a myHarness plugin root "
            "(need .codex-plugin/plugin.json, assets/agents/, skills/)."
        )

    here = Path(__file__).resolve()
    for parent in (here.parent, *here.parents):
        if is_plugin_root(parent):
            return parent
        candidate = parent / "plugins" / "my-harness"
        if is_plugin_root(candidate):
            return candidate

    raise FileNotFoundError(
        "Cannot locate the myHarness plugin root. Run bootstrap from "
        "plugins/my-harness/skills/bootstrap-harness/scripts/bootstrap_harness.py "
        "in a myHarness checkout, or set MYHARNESS_PLUGIN_ROOT to that plugin directory."
    )


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description=(
            "Install myHarness agents, skills, and run-log templates "
            "for Codex and/or Cursor."
        )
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
        help="Install project-scoped or personal agents/skills (default: project).",
    )
    parser.add_argument(
        "--runtime",
        choices=RUNTIME_CHOICES,
        default="both",
        help="Install for Codex, Cursor, or both (default: both).",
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
    parser.add_argument(
        "--skip-skills",
        action="store_true",
        help="Install agents (and project templates) without copying skills.",
    )
    return parser.parse_args()


def plugin_version(root: Path) -> str:
    manifest_path = root / ".codex-plugin" / "plugin.json"
    try:
        payload = json.loads(manifest_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return "unknown"
    version = payload.get("version")
    return version if isinstance(version, str) else "unknown"


def selected_runtimes(runtime: str) -> tuple[str, ...]:
    if runtime == "both":
        return ("codex", "cursor")
    return (runtime,)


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


def install_tree(source_dir: Path, destination_dir: Path, force: bool, dry_run: bool) -> list[str]:
    if not source_dir.is_dir():
        raise FileNotFoundError(f"Bundled source directory is missing: {source_dir}")
    results: list[str] = []
    for source in sorted(source_dir.rglob("*")):
        if not source.is_file():
            continue
        if "__pycache__" in source.parts or source.suffix in {".pyc", ".pyo"}:
            continue
        relative = source.relative_to(source_dir)
        results.append(
            install_file(source, destination_dir / relative, force, dry_run)
        )
    return results


def ensure_gitignore_entries(
    project_root: Path,
    runtimes: tuple[str, ...],
    dry_run: bool,
) -> str:
    path = project_root / ".gitignore"
    existing = path.read_text(encoding="utf-8") if path.is_file() else ""
    lines = set(existing.splitlines())
    missing = [
        entry
        for entry in AUTO_CODE_IGNORE_ENTRIES
        if entry.split("/", 1)[0].lstrip(".") in runtimes and entry not in lines
    ]
    if not missing:
        return f"kept {path} (auto-code runtime entries already present)"
    if dry_run:
        return f"would add auto-code runtime entries to {path}"
    suffix = "" if not existing or existing.endswith("\n") else "\n"
    path.write_text(existing + suffix + "\n".join(missing) + "\n", encoding="utf-8")
    return f"added auto-code runtime entries to {path}"


def runtime_roots(
    *,
    mode: str,
    project_root: Path,
    runtime: str,
) -> tuple[Path | None, Path | None, Path | None, Path | None]:
    """Return codex_agents, cursor_agents, codex_skills, cursor_skills dirs."""
    runtimes = selected_runtimes(runtime)
    codex_agents = cursor_agents = codex_skills = cursor_skills = None

    if mode == "project":
        if "codex" in runtimes:
            codex_agents = project_root / ".codex" / "agents"
            codex_skills = project_root / ".codex" / "skills"
        if "cursor" in runtimes:
            cursor_agents = project_root / ".cursor" / "agents"
            cursor_skills = project_root / ".cursor" / "skills"
    else:
        home = Path.home()
        if "codex" in runtimes:
            codex_agents = home / ".codex" / "agents"
            codex_skills = home / ".codex" / "skills"
        if "cursor" in runtimes:
            cursor_agents = home / ".cursor" / "agents"
            cursor_skills = home / ".cursor" / "skills"

    return codex_agents, cursor_agents, codex_skills, cursor_skills


def main() -> None:
    args = parse_args()
    root = plugin_root()
    assets_root = root / "assets"
    skills_root = root / "skills"
    project_root = Path(args.project_root).expanduser().resolve()

    codex_agents, cursor_agents, codex_skills, cursor_skills = runtime_roots(
        mode=args.mode,
        project_root=project_root,
        runtime=args.runtime,
    )

    results: list[str] = []
    results.extend(
        install_agents(
            assets_root / "agents",
            codex_agents_dir=codex_agents,
            cursor_agents_dir=cursor_agents,
            force=args.force,
            dry_run=args.dry_run,
        )
    )

    if not args.skip_skills:
        if codex_skills is not None:
            results.extend(
                install_tree(skills_root, codex_skills, args.force, args.dry_run)
            )
        if cursor_skills is not None:
            results.extend(
                install_tree(skills_root, cursor_skills, args.force, args.dry_run)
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
        for runtime in selected_runtimes(args.runtime):
            for template_relative in AUTO_CODE_TEMPLATE_PATHS:
                results.append(
                    install_file(
                        assets_root / "templates" / template_relative,
                        project_root / f".{runtime}" / template_relative,
                        args.force,
                        args.dry_run,
                    )
                )
        results.append(
            ensure_gitignore_entries(
                project_root,
                selected_runtimes(args.runtime),
                args.dry_run,
            )
        )

    print(
        f"myHarness {plugin_version(root)} {args.mode} "
        f"runtime={args.runtime} install"
    )
    for result in results:
        print(f"- {result}")
    if args.dry_run:
        print("No files were written.")
    elif args.mode == "project":
        print(
            "Open a new Codex task or Cursor Agent session "
            "before using the installed agents and skills."
        )
    else:
        print(
            "Personal agents/skills installed. "
            "Use project mode for shared repository setup."
        )


if __name__ == "__main__":
    main()
