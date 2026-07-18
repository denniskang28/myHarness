---
name: bootstrap-harness
description: Install myHarness project-scoped Codex agents and pipeline run-log templates into a target repository. Use when a user asks to set up, bootstrap, install, or upgrade myHarness for a repository.
---

# Bootstrap myHarness

Use this skill to install the project-local pieces that a plugin cannot safely
own by itself: custom agent TOML files and pipeline run-log templates.

## Default Mode

Default to `project` mode. It installs the bundled agents into the target
repository's `.codex/agents/` directory and adds only missing files under
`docs/run-logs/`.

Do not overwrite existing agent files, `AGENTS.md`, product documents, Stories,
designs, or run logs unless the user explicitly asks for a force upgrade.

## Inputs

- Target repository root. Default: current workspace.
- Install mode: `project` (default) or `personal`.
- Whether to preview changes with `--dry-run`.
- Explicit approval for `--force` or `personal` mode when those write outside
  the target project.

## Workflow

1. Confirm the target repository and inspect existing `.codex/agents/`,
   `AGENTS.md`, and `docs/run-logs/` paths.
2. Use `project` mode unless the user explicitly wants the agents available in
   every local repository.
3. Run the bundled installer:

```text
python3 scripts/bootstrap_harness.py --project-root <target-repository>
```

4. Report installed and skipped files. A skipped file means the target already
   owns it and no overwrite occurred.
5. Ask the user to open a new Codex task before relying on newly installed
   skills or agents.
6. For a new project, recommend:

```text
Use discovery-to-prd skill to turn the current system analysis into repository baseline documents.
```

## Personal Mode

Use personal mode only after explicit user confirmation:

```text
python3 scripts/bootstrap_harness.py --mode personal
```

It installs the bundled custom agents under `~/.codex/agents/`. It does not
write project documentation or run-log templates. Project mode remains the
recommended team setup because the agent definitions can be committed and
reviewed with the target repository.

## Upgrade Mode

Preview an upgrade first:

```text
python3 scripts/bootstrap_harness.py --project-root <target-repository> --dry-run
```

Only use `--force` after reviewing the target's local changes and receiving
explicit user confirmation:

```text
python3 scripts/bootstrap_harness.py --project-root <target-repository> --force
```

## Boundaries

- Do not invoke `discovery-to-prd`, `prd-to-stories`, or a Story pipeline as
  part of installation unless the user separately requests that work.
- Do not overwrite project-owned content by default.
- Do not use personal mode for a shared team setup.
- Do not claim that installation proves compatibility with every Codex client or
  version. Verify the installed agents in a new task.
