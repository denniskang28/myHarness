---
name: bootstrap-harness
description: Install myHarness project-scoped Codex and Cursor agents, skills, and pipeline run-log templates into a target repository. Use when a user asks to set up, bootstrap, install, or upgrade myHarness for a repository.
---

# Bootstrap myHarness

Use this skill to install the project-local pieces that a plugin cannot safely
own by itself: runtime agent definitions, workflow skills, and pipeline run-log
templates.

## Default Mode

Default to `project` mode with `--runtime both`. It installs:

- Codex: `.codex/agents/` (TOML) and `.codex/skills/`
- Cursor: `.cursor/agents/` (Markdown) and `.cursor/skills/`
- Shared: missing files under `docs/run-logs/`
- Runtime-local: auto-code ledger templates under `.codex/auto-code/` and/or
  `.cursor/auto-code/`, plus matching ignored runtime-state paths in `.gitignore`

Do not overwrite existing agent files, skills, `AGENTS.md`, product documents,
Stories, designs, or run logs unless the user explicitly asks for a force upgrade.

## Inputs

- Target repository root. Default: current workspace.
- Install mode: `project` (default) or `personal`.
- Runtime: `both` (default), `codex`, or `cursor`.
- Whether to preview changes with `--dry-run`.
- Explicit approval for `--force` or `personal` mode when those write outside
  the target project.

## Workflow

1. Confirm the target repository and inspect existing `.codex/`, `.cursor/`,
   `AGENTS.md`, and `docs/run-logs/` paths.
2. Use `project` mode unless the user explicitly wants the agents available in
   every local repository.
3. Default to `--runtime both` unless the user asks for Codex-only or Cursor-only.
4. Run the installer from the **myHarness plugin package** (not only from a
   copied `.cursor/skills` or `.codex/skills` tree). Prefer one of:

```text
# Local myHarness checkout
python3 /absolute/path/to/myHarness/plugins/my-harness/skills/bootstrap-harness/scripts/bootstrap_harness.py \
  --project-root <target-repository> \
  --runtime both

# Inside the myHarness distribution repository itself
python3 plugins/my-harness/skills/bootstrap-harness/scripts/bootstrap_harness.py \
  --project-root . \
  --runtime both
```

If the installer lives only under an already-bootstrapped project's
`.cursor/skills/bootstrap-harness/` (no plugin assets), set
`MYHARNESS_PLUGIN_ROOT` to the checkout's `plugins/my-harness` directory, or
re-run from the checkout path above.

5. Report installed and skipped files. A skipped file means the target already
   owns it and no overwrite occurred.
6. Ask the user to open a new Codex task or Cursor Agent session before relying
   on newly installed skills or agents.
7. For a new project, recommend:

```text
Use discovery-to-prd skill to turn the current system analysis into repository baseline documents.
```

## Personal Mode

Use personal mode only after explicit user confirmation:

```text
python3 /absolute/path/to/myHarness/plugins/my-harness/skills/bootstrap-harness/scripts/bootstrap_harness.py \
  --mode personal \
  --runtime both
```

It installs the bundled agents and skills under `~/.codex/` and/or `~/.cursor/`.
It does not write project documentation or run-log templates. Project mode remains
the recommended team setup because the agent definitions can be committed and
reviewed with the target repository.

## Upgrade Mode

Preview an upgrade first:

```text
python3 /absolute/path/to/myHarness/plugins/my-harness/skills/bootstrap-harness/scripts/bootstrap_harness.py \
  --project-root <target-repository> \
  --runtime both \
  --dry-run
```

Only use `--force` after reviewing the target's local changes and receiving
explicit user confirmation:

```text
python3 /absolute/path/to/myHarness/plugins/my-harness/skills/bootstrap-harness/scripts/bootstrap_harness.py \
  --project-root <target-repository> \
  --runtime both \
  --force
```

## Boundaries

- Do not invoke `discovery-to-prd`, `prd-to-stories`, or a Story pipeline as
  part of installation unless the user separately requests that work.
- Do not overwrite project-owned content by default.
- Do not use personal mode for a shared team setup.
- Do not claim that installation proves compatibility with every Codex or Cursor
  client version. Verify the installed agents in a new session.
