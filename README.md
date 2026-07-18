# myHarness: Harness Engineering for Codex

[简体中文](README.zh-CN.md)

An open-source, repository-local engineering harness for Codex. It turns product
discovery into reviewable software delivery: a documented baseline, executable
Stories, approved technical designs, implementation, regression tests,
independent review, and a pull request.

It is not an autonomous code factory. People retain approval over product scope,
technical design, and delivery.

## Why This Exists

Harness engineering is increasingly discussed as a way to make coding agents
more reliable. When this project started, we could not find a concrete,
end-to-end, open-source example that showed how to turn that idea into a
usable software engineering system.

This project is that example. It makes the important context durable in the
repository instead of leaving it only in chat history, and it puts explicit
human gates around scope, design, risk, and delivery.

## Choose Your Entry Point

| Your situation | Start here | Outcome |
| --- | --- | --- |
| You are building a new system from an idea or a set of conversations. | `discovery-to-prd` | An approved product and architecture baseline, then a Story backlog. |
| A delivered batch has a bug, a small request, or unexpected behavior. | `change-triage` | An evidence-based direct repair, follow-up Story, or baseline-update path. |
| You have a Claude Design artifact, Figma export, screenshots, or a HTML prototype. | `ui-reference-intake` or `partial-ui-reference-intake` | Adopted UI requirements and a safe route to design and implementation. |

All three routes converge on the same delivery contract:

```mermaid
flowchart LR
    A["Confirmed Story"] --> B["Approved technical design"]
    B --> C["Development"]
    C --> D["Automated tests"]
    D -- "fails" --> C
    D -- "passes" --> E["Independent review"]
    E --> F["Commit, push, and pull request"]
```

## Install myHarness

myHarness is distributed as a Codex plugin plus a project bootstrap step. The
plugin makes the reusable skills available; the bootstrap installs the five
project-scoped custom agents and the run-log templates that the Story pipeline
needs.

### Install a published release

After this repository is published to GitHub, install a pinned release through
its Marketplace:

```text
codex plugin marketplace add denniskang28/myHarness --ref v0.1.0
codex plugin add my-harness@my-harness
```

Desktop users can also select the Marketplace in the Plugins Directory and
install `myHarness` there. Open a new Codex task after installation.

### Install from a local checkout

For contributors or local evaluation, add this repository as a Marketplace
source, then install the plugin:

```text
codex plugin marketplace add /absolute/path/to/myHarness
codex plugin add my-harness@my-harness
```

### Manual installation without a plugin

For a quick local trial, an offline environment, or a small team, copy the
project configuration directly. Use this command only when the target project
does not already have a `.codex/` directory:

```text
cp -R /absolute/path/to/myHarness/.codex /path/to/your-project/.codex
```

Also copy the run-log templates required by `story-pipeline-agent`:

```text
mkdir -p /path/to/your-project/docs/run-logs
cp -R /absolute/path/to/myHarness/plugins/my-harness/assets/templates/docs/run-logs/. /path/to/your-project/docs/run-logs/
```

Open a new Codex task in the target project after copying. If the target already
has `.codex/`, do not overwrite it with these commands. Compare and merge the
agents and skills deliberately, preserving the target project's configuration.
Use the plugin route when you need versioned installation and upgrades.

### Bootstrap a target repository

In a new Codex task opened in the target repository, use the bundled
`bootstrap-harness` skill:

```text
Bootstrap myHarness in this repository in project mode.
```

Project mode installs missing files only:

```text
.codex/agents/
  design-agent.toml
  dev-agent.toml
  review-agent.toml
  story-pipeline-agent.toml
  test-agent.toml

docs/run-logs/
  README.md
  index.md
```

It does not overwrite existing agent files, `AGENTS.md`, baselines, Stories,
designs, or logs. Preview an upgrade before an explicit force upgrade. Personal
mode installs agents under `~/.codex/agents/` for one developer, but project
mode is the recommended team setup because the installed agents can be reviewed
and committed with the repository.

Pin a release tag for team adoption rather than installing from `main`. The
coordinated delivery path additionally needs usable role delegation, a Git
repository, a test environment, and Git remote credentials if it is expected to
commit, push, or create a pull request.

## Quick Start: From Discovery to Stories

After the harness is available in a target Git repository, bring the problem
statement, notes, product constraints, architecture ideas, known risks, and
rejected options to a Codex conversation.

### 1. Create a durable baseline

```text
Use discovery-to-prd skill to turn the current system analysis into repository baseline documents.
```

`discovery-to-prd` typically creates or updates `AGENTS.md` and the initial
product, architecture, decision, open-question, testing, current-state, and
workflow documents. It does not write application code or detailed Stories.

### 2. Resolve material Open Questions

Do not generate Stories merely because a first PRD exists. First resolve Open
Questions that materially affect product scope, architecture, permissions, data
semantics, public API contracts, dependencies, or the test strategy. Reconcile
the baseline after those conversations, then approve it explicitly.

```text
PRD baseline approved.
```

Non-blocking questions may remain visible in `docs/open-questions.md`, but a
Story whose requirements, dependencies, or testability are unclear must remain
blocked rather than being guessed into implementation.

### 3. Generate Features and Stories

```text
Use prd-to-stories skill to generate the initial features, stories, roadmap, and story test matrix from the approved baseline.
```

This produces an ordered, dependency-aware backlog. Each Story has its own
acceptance criteria, required test levels, links to relevant decisions and Open
Questions, and a stable identifier such as `S-001`.

### 4. Implement a Story with the pipeline

Use the pipeline as the default entry point for implementing a confirmed Story:

```text
Use story-pipeline-agent to implement S-001.
```

The pipeline owns the design gate. It reuses a current `Approved` design when
one exists, or invokes `design-agent` when the design is missing, stale, or
incomplete. If a material design decision needs human approval, the pipeline
stops at that gate; approve the design, then resume the pipeline. A user may
also explicitly authorize implementation from a `Proposed` design.

You can choose to review the design before starting the wider delivery flow:

```text
Use design-agent to design S-001.
```

After the design is approved, call `story-pipeline-agent` with the same Story
ID. When its required role agents, test environment, Git remote, and credentials
are available, the pipeline workflow instructs the coordinator to create or
confirm a feature branch, delegate development, testing, and review, record the
run, and create a pull request after verification passes. The pipeline never
auto-merges.

## Use Case: Greenfield Product Development

```mermaid
flowchart LR
    A["Conversations, notes, constraints"] --> B["discovery-to-prd"]
    B --> C["Draft baseline: PRD, architecture, decisions, OQs, testing"]
    C --> D{"Material OQs resolved?"}
    D -- "no" --> E["Human clarification and baseline reconciliation"]
    E --> C
    D -- "yes" --> F{"Baseline approved?"}
    F -- "no" --> E
    F -- "yes" --> G["prd-to-stories"]
    G --> H["Features, Stories, roadmap, test matrix"]
```

Use this path when the team is still discovering what to build. The goal is not
to turn a conversation directly into code. The goal is to make the product and
engineering contract inspectable by every later agent and reviewer.

The generated baseline separates confirmed requirements from drafts, proposed
and accepted decisions, rejected options, out-of-scope work, and Open Questions.
That distinction prevents a plausible idea in one conversation from silently
becoming an implementation requirement.

## Use Case: Changes After a Batch Is Delivered

Do not treat every apparently small request as a direct patch. Once a batch of
Stories is delivered, the expected behavior may be defined by the PRD, an
accepted decision, a Story, a design, a test, or the current implementation.

```text
Use change-triage to analyze this request against the approved repository evidence:
[describe the observed behavior, expected outcome, reproduction, and affected area]
```

`change-triage` is read-only. It classifies the request as a `Defect`,
`Correction`, `Enhancement`, `New`, `Refactor`, or `Investigation`; recommends a
direct patch, Story, or Feature; identifies baseline impact and risk gates; and
then stops for human confirmation.

This bundle does not currently include a dedicated small-fix skill. After a
confirmed direct-patch recommendation, follow the host repository's repair and
regression-verification conventions rather than treating triage as an
implementation command.

```mermaid
flowchart TD
    A["Bug report or small request"] --> B["change-triage"]
    B --> C{"Human confirms classification"}
    C -- "bounded Defect or Refactor" --> D["Direct repair and regression verification"]
    C -- "independent outcome" --> E["Linked follow-up Story"]
    C -- "baseline semantics change" --> F["update-prd"]
    F --> G{"Incremental baseline approved?"}
    G -- "yes" --> H["prd-to-stories in incremental mode"]
    H --> E
    E --> I["Design, development, test, review"]
```

Use `update-prd` before Story planning when confirmed work changes product
scope, business rules, architecture, API or event contracts, authorization,
data semantics, PII or egress policy, or an accepted decision. After explicit
incremental baseline approval, run `prd-to-stories` in incremental mode.

Implemented Stories are historical evidence. Do not rewrite their meaning to
fit a later request. Create a linked Story using relationships such as
`Extends`, `Modifies`, `Replaces`, or `Supersedes`.

## Use Case: UI from Claude Design, Figma, or Prototypes

Claude Design artifacts, Figma exports, screenshots, HTML/CSS packages, and
demo flows are design evidence. They are not production source code and they do
not override the approved product baseline.

Use a full intake for a screen, flow, or prototype package:

```text
Use ui-reference-intake to analyze this UI reference at [path or export].
Create draft adoption notes only; do not implement or copy prototype code.
```

Use a scoped intake for one component, state, or interaction:

```text
Use partial-ui-reference-intake for the [component, state, or interaction] in [path or export].
Map it to the existing repository requirements and recommend the next workflow.
```

The current intake skills accept local HTML, folders, CSS, JavaScript, assets,
screenshots, and user notes. Export a Figma frame or provide another accessible
reference instead of assuming a particular Figma connector is installed.

```mermaid
flowchart LR
    A["UI reference"] --> B{"Whole flow or scoped element?"}
    B -- "whole flow" --> C["ui-reference-intake"]
    B -- "component, state, or interaction" --> D["partial-ui-reference-intake"]
    C --> E["Visual reference, adopted requirements, demo-only behavior, OQs"]
    D --> E
    E --> F{"Baseline impact?"}
    F -- "already approved" --> G["Update or confirm Story design"]
    F -- "new or conflicting behavior" --> H["change-triage or update-prd"]
    G --> I["Implementation, test, review"]
    H --> I
```

By default, UI intake is read-only. It separates visual reference, product
behavior, fake or demo data, prototype-only code, unsafe behavior, and Open
Questions. HTML or JavaScript from a prototype must not be copied into product
code by default. Hardcoded users, tenants, action IDs, API responses, and local
storage values are demo data unless the repository baseline independently
approves them.

When asked to save a full intake, its notes belong under
`docs/design-references/ui/<prototype-slug>/`. A scoped reference note belongs
under `docs/design-references/ui/<prototype-slug>/notes/`.

## Repository Artifacts

The distribution repository contains the Marketplace and the installable plugin:

```text
.agents/plugins/marketplace.json  myHarness Marketplace catalog
plugins/my-harness/               Plugin manifest, skills, bootstrap assets, and templates
```

The bootstrap then installs project-scoped agents while the workflow creates
durable, project-specific evidence in the target repository. Commit the latter
with the code so future work does not depend on chat memory.

```text
.codex/
  agents/                         Role definitions for the delivery pipeline
  skills/                         Reusable workflow instructions

AGENTS.md                         Project-level engineering rules and sources of truth

docs/
  prd.md                          Product baseline
  architecture.md                 System boundaries and technical direction
  decisions.md                    Accepted, proposed, rejected, and superseded decisions
  open-questions.md               Unresolved questions and their impact
  testing.md                      Test strategy and Story Test Matrix
  current-state.md                Current phase, risks, and recommended next action
  codex-workflow.md               Repository-specific Codex workflow
  handoff/                        Discovery handoff material
  features/                       Feature-level planning records
  stories/                        Independently deliverable Story records
  story-roadmap.md                Dependencies, batches, and delivery sequence
  story-change-log.md             Planning and backlog history
  designs/                        Durable technical designs for Stories or batches
  design-references/ui/           Saved UI-intake evidence and notes
  run-logs/                       Story-pipeline coordination logs
```

Some artifacts are created only when the project needs them. For example,
`docs/api-contract.md` is maintained when confirmed work affects public API or
event contracts.

The pipeline uses `docs/run-logs/README.md` as its log-format contract. This
bundle does not currently ship that template, so adopting repositories should
add it before using the pipeline or the release should include it as a template.

## Agents

| Agent | Responsibility |
| --- | --- |
| `story-pipeline-agent` | Coordinates a confirmed Story or small batch. It must actually delegate development, testing, and review, and delegates design when the design gate needs it; a current approved design may satisfy that gate. When the required environment and credentials are available, its workflow directs it to maintain run logs, create a branch, and after success commit, push, and open a PR. |
| `design-agent` | Produces or updates a durable technical design under `docs/designs/`; it does not implement business code. |
| `dev-agent` | Implements a confirmed Story according to its saved design and hands exact verification targets to testing. |
| `test-agent` | Adds or updates automated regression coverage, runs relevant checks, reports metrics, and classifies failures. |
| `review-agent` | Reviews a branch or PR against the Story, design, baseline, and tests. It reports findings; it does not change code by default. |

## Skills

| Skill | What it does |
| --- | --- |
| `discovery-to-prd` | Turns discovery conversations and evidence into an initial product and architecture baseline. |
| `prd-to-stories` | Converts an approved baseline into Features, Stories, a roadmap, dependencies, and a Story Test Matrix; it also supports incremental planning. |
| `change-triage` | Performs read-only evidence-based classification for an unexpected behavior or proposed change, then waits for confirmation. |
| `update-prd` | Incrementally updates an approved baseline after confirmed requirements change, without editing Stories or application code. |
| `ui-reference-intake` | Analyzes a complete external UI reference and creates planning inputs without copying prototype code. |
| `partial-ui-reference-intake` | Applies the same UI-reference discipline to one component, state, or interaction. |
| `story-pipeline` | Defines the coordinated branch-to-PR procedure for a confirmed Story or tightly related batch. |
| `story-design` | Defines how a Story becomes an approved technical design. |
| `story-development` | Defines implementation work from a confirmed Story and saved design. |
| `test-and-regression` | Defines Story-level test creation, execution, reporting, and failure classification. |
| `review` | Defines formal review against requirements, design, architecture, decisions, and tests. |

## Approval and Safety Gates

- Do not generate implementation-ready Stories from an unapproved baseline or from material unresolved Open Questions.
- Do not code a Story until its design is `Approved`, unless a user explicitly authorizes a `Proposed` design.
- `change-triage` and UI intake begin with evidence gathering, not implementation.
- The pipeline performs at most three development/test rounds before reporting a failure or blocker.
- Do not weaken valid tests merely to make a suite pass.
- The pipeline does not auto-merge. A human remains responsible for reviewing and merging the pull request.
- If required delegation, design approval, a dependency, or a safe test environment is unavailable, the pipeline stops with a failure report rather than simulating a role or guessing past a gate.

## Adopting an Existing Repository

Start by preserving the repository's current `AGENTS.md`, documentation, CI,
branch policy, and test conventions. Use discovery only to establish or
reconcile the missing baseline; do not use it to erase existing engineering
history. For a requested change, prefer `change-triage` before deciding whether
the work is a repair, a new Story, or a baseline change.

Adopt the harness incrementally: establish the baseline, plan the next
independent Story, run the design gate, and verify the first delivery before
expanding it to the rest of the backlog.
