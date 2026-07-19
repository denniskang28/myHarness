#!/usr/bin/env python3
"""Render canonical agent YAML into Codex TOML and Cursor Markdown."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any


AGENT_STEMS = (
    "auto-code-agent",
    "design-agent",
    "dev-agent",
    "review-agent",
    "story-pipeline-agent",
    "test-agent",
)


@dataclass(frozen=True)
class AgentSpec:
    name: str
    description: str
    instructions: str
    model: str = "inherit"
    readonly: bool = False


def _parse_scalar(raw: str) -> Any:
    value = raw.strip()
    if value in {"true", "True"}:
        return True
    if value in {"false", "False"}:
        return False
    if (value.startswith('"') and value.endswith('"')) or (
        value.startswith("'") and value.endswith("'")
    ):
        return value[1:-1]
    return value


def load_agent_yaml(path: Path) -> AgentSpec:
    """Parse the narrow agent YAML schema used by myHarness (no PyYAML dependency)."""
    text = path.read_text(encoding="utf-8")
    data: dict[str, Any] = {}
    lines = text.splitlines()
    i = 0
    while i < len(lines):
        line = lines[i]
        if not line.strip() or line.lstrip().startswith("#"):
            i += 1
            continue
        if ":" not in line:
            raise ValueError(f"Invalid agent YAML line in {path}: {line!r}")
        key, rest = line.split(":", 1)
        key = key.strip()
        rest = rest.strip()
        if rest == "|":
            block: list[str] = []
            i += 1
            while i < len(lines):
                next_line = lines[i]
                if next_line == "":
                    block.append("")
                    i += 1
                    continue
                if next_line.startswith("  "):
                    block.append(next_line[2:])
                    i += 1
                    continue
                break
            # Drop a single trailing empty line commonly left by block scalars.
            while block and block[-1] == "":
                block.pop()
            data[key] = "\n".join(block)
            continue
        data[key] = _parse_scalar(rest)
        i += 1

    missing = [field for field in ("name", "description", "instructions") if field not in data]
    if missing:
        raise ValueError(f"Agent YAML {path} missing fields: {', '.join(missing)}")

    return AgentSpec(
        name=str(data["name"]),
        description=str(data["description"]),
        instructions=str(data["instructions"]).rstrip() + "\n",
        model=str(data.get("model", "inherit")),
        readonly=bool(data.get("readonly", False)),
    )


def render_codex_toml(spec: AgentSpec) -> str:
    instructions = spec.instructions.rstrip("\n")
    return (
        f'name = "{spec.name}"\n'
        f'description = "{spec.description}"\n'
        "\n"
        'instructions = """\n'
        f"{instructions}\n"
        '"""\n'
    )


def render_cursor_markdown(spec: AgentSpec) -> str:
    frontmatter = [
        "---",
        f"name: {spec.name}",
        f"description: {spec.description}",
        f"model: {spec.model}",
    ]
    if spec.readonly:
        frontmatter.append("readonly: true")
    frontmatter.append("---")
    body = spec.instructions.rstrip() + "\n"
    return "\n".join(frontmatter) + "\n\n" + body


def iter_agent_specs(agents_dir: Path) -> list[AgentSpec]:
    specs: list[AgentSpec] = []
    for stem in AGENT_STEMS:
        path = agents_dir / f"{stem}.yaml"
        if not path.is_file():
            raise FileNotFoundError(f"Canonical agent source missing: {path}")
        specs.append(load_agent_yaml(path))
    return specs


def write_text(path: Path, content: str, force: bool, dry_run: bool) -> str:
    if path.exists() and not force:
        return f"skipped {path} (already exists)"
    action = "replace" if path.exists() else "install"
    if dry_run:
        return f"would {action} {path}"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    completed = "replaced" if action == "replace" else "installed"
    return f"{completed} {path}"


def install_agents(
    agents_dir: Path,
    *,
    codex_agents_dir: Path | None,
    cursor_agents_dir: Path | None,
    force: bool,
    dry_run: bool,
) -> list[str]:
    results: list[str] = []
    for spec in iter_agent_specs(agents_dir):
        if codex_agents_dir is not None:
            results.append(
                write_text(
                    codex_agents_dir / f"{spec.name}.toml",
                    render_codex_toml(spec),
                    force,
                    dry_run,
                )
            )
        if cursor_agents_dir is not None:
            results.append(
                write_text(
                    cursor_agents_dir / f"{spec.name}.md",
                    render_cursor_markdown(spec),
                    force,
                    dry_run,
                )
            )
    return results
