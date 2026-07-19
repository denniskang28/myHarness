# myHarness：面向 Codex 与 Cursor 的 Harness Engineering 系统

[English](README.md)

这是一个开源、运行在仓库内的工程 harness，同时支持 Codex 与 Cursor。它把产品发现逐步转化为可审查的软件交付：可追溯的基线、可执行的 Stories、经批准的技术设计、实现、回归测试、独立评审和 Pull Request。

它不是自动化代码工厂。产品范围、技术设计和最终交付始终由人负责。

## 为什么要做这个项目

Harness Engineering 正逐渐成为让 Coding Agent 更可靠的实践方向。但在开始这个项目时，我们找不到一个具体、端到端、可复用的开源实现，能够展示如何把这套理念真正落地为日常软件工程系统。

这个项目就是这样的一个例子。它把关键上下文沉淀在仓库中，而不是只留在聊天记录里；它也在范围、设计、风险和交付之间设置明确的人工门禁。

## 按场景选择入口

| 你现在的情况 | 从哪里开始 | 你会得到什么 |
| --- | --- | --- |
| 正从一个想法或多轮讨论开始构建新系统。 | `discovery-to-prd` | 经批准的产品与架构基线，以及后续的 Story backlog。 |
| 一批功能已经交付，出现 bug、小需求或预期之外的行为。 | `change-triage` | 有证据支撑的直接修复、follow-up Story 或基线更新路径。 |
| 有 Claude Design 产物、Figma 导出、截图或 HTML 原型。 | `ui-reference-intake` 或 `partial-ui-reference-intake` | 可采纳的 UI 要求和一条安全的设计、实现路径。 |

三条路径最终都收束到同一套交付契约：

```mermaid
flowchart LR
    A["Confirmed Story"] --> B["Approved technical design"]
    B --> C["Development"]
    C --> D["Automated tests"]
    D -- "fails" --> C
    D -- "passes" --> E["Independent review"]
    E --> F["Commit, push, and pull request"]
```

## 安装 myHarness

myHarness 采用双原生布局：权威源在 `plugins/my-harness/`，再通过 bootstrap 为
**Codex**（`.codex/`）和/或 **Cursor**（`.cursor/`）安装 runtime 适配层。Skills
内容一致；agents 分别渲染为 Codex TOML 与 Cursor Markdown。

### Codex：安装已发布版本

仓库发布到 GitHub 后，通过 Marketplace 安装一个固定版本：

```text
codex plugin marketplace add denniskang28/myHarness --ref v0.2.0
codex plugin add my-harness@my-harness
```

新团队应使用同时支持 Codex 与 Cursor 的 `v0.2.0`。`v0.1.0` 继续保留，用于复现最初仅支持 Codex 的版本。`main` 是开发分支，不建议作为团队安装来源。

桌面端用户也可以在 Plugins Directory 中选择该 Marketplace 并安装 `myHarness`。
然后执行 bootstrap（见下），并新开一个 Codex task。

### Codex：从本地 checkout 安装

贡献者或本地评估时，将当前仓库作为 Marketplace source，再安装 plugin：

```text
codex plugin marketplace add /absolute/path/to/myHarness
codex plugin add my-harness@my-harness
```

### Cursor：从本地 checkout 安装

Cursor 从 `.cursor/skills/` 加载 skills，从 `.cursor/agents/` 加载 subagents。
从本仓库 checkout 后，对目标项目执行 bootstrap（默认同时安装两个 runtime）：

```text
python3 /absolute/path/to/myHarness/plugins/my-harness/skills/bootstrap-harness/scripts/bootstrap_harness.py \
  --project-root /path/to/your-project \
  --runtime both
```

仅安装 Cursor：

```text
python3 /absolute/path/to/myHarness/plugins/my-harness/skills/bootstrap-harness/scripts/bootstrap_harness.py \
  --project-root /path/to/your-project \
  --runtime cursor
```

安装后请新开 Cursor Agent 会话。若要从目标项目里已复制的 skill 再次执行
bootstrap，请改用 myHarness checkout 中的安装脚本路径，或将
`MYHARNESS_PLUGIN_ROOT` 设为该 checkout 的 `plugins/my-harness` 目录。

### 不使用 bootstrap 的手动安装

本地快速试用可直接复制预渲染树。仅当目标项目尚未拥有对应目录时使用：

```text
cp -R /absolute/path/to/myHarness/.codex /path/to/your-project/.codex
cp -R /absolute/path/to/myHarness/.cursor /path/to/your-project/.cursor
mkdir -p /path/to/your-project/docs/run-logs
cp -R /absolute/path/to/myHarness/plugins/my-harness/assets/templates/docs/run-logs/. /path/to/your-project/docs/run-logs/
```

目标已有 `.codex/` 或 `.cursor/` 时，请有意识地比较合并。需要安全预览时优先使用
bootstrap 的 `--dry-run`。

### 初始化目标仓库

在目标仓库中新开 Codex task 或 Cursor Agent 会话，然后调用 bundled 的
`bootstrap-harness` skill：

```text
Bootstrap myHarness in this repository in project mode.
```

或直接运行安装器（默认 `--runtime both`）：

```text
python3 plugins/my-harness/skills/bootstrap-harness/scripts/bootstrap_harness.py \
  --project-root <target-repository> \
  --runtime both
```

Project mode 只安装缺失的文件：

```text
.codex/agents/*.toml
.codex/skills/
.cursor/agents/*.md
.cursor/skills/
.codex/auto-code/ 或 .cursor/auto-code/

docs/run-logs/
  README.md
  index.md
```

它不会覆盖已有 agent 文件、skills、`AGENTS.md`、基线、Stories、设计或日志。显式
`--force` 前应先用 `--dry-run` 预览。Personal mode 会安装到 `~/.codex/` 和/或
`~/.cursor/`；团队应默认采用 project mode，使安装后的 agents 能和仓库一起被审阅和提交。

维护本分发仓库时，从 plugin 权威源再生双树：

```text
python3 scripts/sync_runtime_trees.py --runtime both
```

团队接入时应固定 release tag，而不是直接安装 `main`。编排式交付还需要可用的角色委派、Git 仓库和测试环境；如果要提交、推送或创建 Pull Request，还需要 Git 远程权限与凭据。

## 在 Cursor 中使用 myHarness

### 直接在本仓库使用

本分发仓库已经包含 `.cursor/agents/` 与 `.cursor/skills/`。用 Cursor 打开后，
请先**新开一个 Agent 会话**，以便加载最新的 skills 和 subagents。

可在 Agent 聊天中用 `/` 搜索 skill，或直接用简短提示：

```text
Use discovery-to-prd skill to turn the current system analysis into repository baseline documents.
```

```text
Use design-agent to design S-001.
```

```text
Use story-pipeline-agent to implement S-001.
```

项目角色 agents（`design-agent`、`dev-agent`、`test-agent`、`review-agent`、
`story-pipeline-agent`）会作为 Cursor subagent 可用。Pipeline 协调者必须通过
Task/subagent 工具真实委派这些角色，不能自己代做。

### 安装到业务项目

从 myHarness checkout 执行：

```text
python3 /absolute/path/to/myHarness/plugins/my-harness/skills/bootstrap-harness/scripts/bootstrap_harness.py \
  --project-root /path/to/your-project \
  --runtime cursor
```

可先加 `--dry-run` 预览。若业务项目也要保留 Codex 适配层，使用
`--runtime both`。然后用 Cursor **打开该业务项目**，再新开 Agent 会话后调用
skills 或 agents。

### 推荐 Cursor 提示词

| 阶段 | 提示词 |
| --- | --- |
| 建基线 | `Use discovery-to-prd skill to turn the current system analysis into repository baseline documents.` |
| 批准基线 | `PRD baseline approved.` |
| 拆 Stories | `Use prd-to-stories skill to generate the initial features, stories, roadmap, and story test matrix from the approved baseline.` |
| 交付 Story | `Use story-pipeline-agent to implement S-001.` |
| 变更分类 | `Use change-triage to analyze this request against the approved repository evidence: ...` |

交付链：

```text
story-pipeline-agent
  -> 设计门禁需要时调用 design-agent
  -> dev-agent <-> test-agent（最多 3 轮）
  -> review-agent
  -> commit、push、创建 Pull Request
```

### Cursor 注意事项

- 安装或升级时，优先从 myHarness checkout 的 plugin 脚本路径运行 bootstrap，
  不要只依赖目标项目里复制出来的 `.cursor/skills/bootstrap-harness`。
- 在本仓库修改 `plugins/my-harness/` 后，执行
  `python3 scripts/sync_runtime_trees.py --runtime both` 再生双树。
- 安装或升级后务必新开 Agent 会话，否则 Cursor 可能看不到新的 skills/agents。

## 快速开始：从发现到 Stories

在目标 Git 仓库中确认 harness 已可用后，把问题陈述、访谈或讨论记录、产品约束、架构想法、已知风险和被否决的方案带入与 Codex 或 Cursor 的对话。

### 1. 生成可长期维护的基线

```text
Use discovery-to-prd skill to turn the current system analysis into repository baseline documents.
```

`discovery-to-prd` 通常会创建或更新 `AGENTS.md`，以及产品、架构、决策、Open Questions、测试、当前状态和工作流文档。它不会编写业务代码或详细 Stories。

### 2. 先处理影响重大的 Open Questions

不要因为已经有了一版 PRD 就立刻生成 Stories。先处理会实质影响产品范围、架构、权限、数据语义、公开 API 契约、依赖关系或测试策略的 Open Questions。完成讨论后，让 agent 同步基线，再明确批准它。

```text
PRD baseline approved.
```

不阻塞的疑问可以继续保留在 `docs/open-questions.md` 中；但只要某个 Story 的需求、依赖或可测试性不清楚，它就必须保持 `Blocked`，不能靠猜测进入实现。

### 3. 生成 Features 和 Stories

```text
Use prd-to-stories skill to generate the initial features, stories, roadmap, and story test matrix from the approved baseline.
```

该步骤会生成有开发顺序和依赖关系的 backlog。每个 Story 都有独立的验收标准、所需测试级别、相关决策和 Open Questions 链接，以及例如 `S-001` 的稳定标识符。

### 4. 通过 pipeline 实施一个 Story

默认应由 pipeline 作为实施一个 Confirmed Story 的入口：

```text
Use story-pipeline-agent to implement S-001.
```

Pipeline 拥有设计门禁。已有当前 `Approved` 设计时，它会复用该设计；设计缺失、过期或不完整时，它会调用 `design-agent`。若关键设计决定需要人工批准，pipeline 会停在这个门禁处；批准设计后再继续运行 pipeline。用户也可以明确授权从 `Proposed` 设计开始实现。

也可以选择先单独审阅设计，再启动完整交付流程：

```text
Use design-agent to design S-001.
```

设计批准后，再以相同的 Story ID 调用 `story-pipeline-agent`。当所需角色 agent、测试环境、Git remote 和凭据可用时，pipeline 工作流会要求协调者创建或确认功能分支，委派开发、测试和评审，记录运行过程，并在验证通过后创建 Pull Request。Pipeline 绝不会自动合并。

### 5. 实验性功能：编排下一个符合条件的 Story

`auto-code-agent` 是一个实验性的外层协调器，适合希望 harness 每次只选择并交付一个符合条件 Story 的团队。它仍调用标准 pipeline，并保留设计、开发、测试、评审和 PR 门禁。

该能力会先在 `v0.3.0-alpha.1` 预发布版本中提供。除非明确要评估 auto-code，否则不要用 alpha 版本替换稳定的 `v0.2.0` 团队安装：

```text
codex plugin marketplace add denniskang28/myHarness --ref v0.3.0-alpha.1
codex plugin add my-harness@my-harness
```

```text
Use auto-code-agent to select and deliver the next eligible Story.
```

默认止于已验证的 PR handoff。工作区状态、Git/PR/CI 证据或 Story 文档无法对账时，它会停止。只有用户为当次运行明确启用受控合并，且所有门禁均通过后，才允许 merge。

## 场景一：从零到一开发产品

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

当团队还在探索“要做什么”时，使用这条路径。目的不是把一段对话直接变成代码，而是让之后的每个 agent 和 reviewer 都能检查产品与工程契约。

生成的基线会明确区分已确认需求、草案、待批准和已接受的决策、被否决的方案、范围外工作以及 Open Questions。这样可以避免一次讨论中的合理想法悄悄变成实现要求。

## 场景二：一批 Stories 完成后的零星变更

不要把所有看起来很小的请求都直接当作补丁。功能交付后，预期行为可能由 PRD、已接受决策、Story、设计、测试或当前实现定义。

```text
Use change-triage to analyze this request against the approved repository evidence:
[describe the observed behavior, expected outcome, reproduction, and affected area]
```

`change-triage` 是只读的。它会把请求分类为 `Defect`、`Correction`、`Enhancement`、`New`、`Refactor` 或 `Investigation`；推荐 direct patch、Story 或 Feature；识别基线影响和风险门禁；然后停下来等待人工确认。

当前 bundle 没有专门的 small-fix skill。得到已确认的 direct-patch 建议后，应遵循宿主仓库既有的修复和回归验证约定，不能把 triage 当成实现命令。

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

当已确认的变更会改变产品范围、业务规则、架构、API 或事件契约、权限、数据语义、PII 或外发策略，或已接受的决策时，先运行 `update-prd`，再在人工批准增量基线后运行 `prd-to-stories` 的增量模式。

已实现的 Story 是历史证据。不要为了适应新请求而改写它的原意；应当创建一个关联的新 Story，并使用 `Extends`、`Modifies`、`Replaces` 或 `Supersedes` 等关系。

## 场景三：用 Claude Design、Figma 或原型开发 UI

Claude Design 产物、Figma 导出、截图、HTML/CSS 包和演示流程都是设计证据。它们不是生产代码，也不能覆盖已经批准的产品基线。

整页、完整流程或原型包使用 full intake：

```text
Use ui-reference-intake to analyze this UI reference at [path or export].
Create draft adoption notes only; do not implement or copy prototype code.
```

单个组件、状态或交互使用 scoped intake：

```text
Use partial-ui-reference-intake for the [component, state, or interaction] in [path or export].
Map it to the existing repository requirements and recommend the next workflow.
```

当前 intake skills 接受本地 HTML、目录、CSS、JavaScript、资源、截图和用户说明。请导出 Figma frame 或提供其他可访问的参考，而不是假定系统已安装某个特定 Figma connector。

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

默认情况下，UI intake 是只读的。它会区分视觉参考、产品行为、假数据或 demo 数据、原型专用代码、不安全行为和 Open Questions。默认不能把原型 HTML 或 JavaScript 复制到产品代码里。硬编码用户、租户、action ID、API 响应和 local storage 值都属于 demo 数据，除非仓库基线独立批准了它们。

如果用户要求保存完整 intake，文档位于 `docs/design-references/ui/<prototype-slug>/`；局部参考说明则位于 `docs/design-references/ui/<prototype-slug>/notes/`。

## 仓库中的文件体系

分发仓库包含 Marketplace 和可安装 plugin：

```text
.agents/plugins/marketplace.json  Codex Marketplace 目录
plugins/my-harness/               权威源：skills、agent YAML、templates
scripts/sync_runtime_trees.py     从 plugin 再生 .codex/ 与 .cursor/
.codex/                           预渲染的 Codex agents + skills
.cursor/                          预渲染的 Cursor agents + skills
```

bootstrap 按所选 runtime 安装项目级 agents 与 skills；工作流会在目标仓库内生成可长期维护的项目证据。后者应该和代码一起提交，确保未来工作不依赖聊天记忆。

```text
.codex/
  agents/                         Codex 角色 agents（*.toml）
  skills/                         可复用的工作流指令

.cursor/
  agents/                         Cursor 角色 subagents（*.md）
  skills/                         与 .codex/skills 相同的工作流指令

AGENTS.md                         项目级工程规则与事实来源

docs/
  prd.md                          产品基线
  architecture.md                 系统边界和技术方向
  decisions.md                    Accepted、Proposed、Rejected、Superseded 决策
  open-questions.md               未解决问题及其影响
  testing.md                      测试策略和 Story Test Matrix
  current-state.md                当前阶段、风险和下一步建议
  agent-workflow.md               仓库特定的 agent 工作流
  handoff/                        发现阶段的交接材料
  features/                       Feature 级规划记录
  stories/                        可独立交付的 Story 记录
  story-roadmap.md                依赖、批次和交付顺序
  story-change-log.md             规划和 backlog 历史
  designs/                        Story 或批次的长期技术设计
  design-references/ui/           已保存的 UI intake 证据与说明
  run-logs/                       Story pipeline 的编排日志
```

有些文件只会在项目需要时生成。例如，确认的工作影响公开 API 或事件契约时，才维护 `docs/api-contract.md`。

Pipeline 使用 `docs/run-logs/README.md` 作为日志格式契约。该模板随 bundle 提供于
`plugins/my-harness/assets/templates/docs/run-logs/`，并由 bootstrap 安装到目标仓库。

## Agents

| Agent | 职责 |
| --- | --- |
| `auto-code-agent` | 可选的外层协调器：对账证据、最多选择一个符合条件的 Story，并调用标准 pipeline。它不直接实现或评审；默认止于已验证的 PR handoff。 |
| `story-pipeline-agent` | 编排一个 Confirmed Story 或紧密相关的批次。它必须实际委派开发、测试和评审，并在设计门禁需要时委派设计；已有当前且 Approved 的设计可以满足该门禁。所需环境和凭据可用时，其工作流要求它维护 run log、创建分支，并在成功后提交、推送和创建 PR。 |
| `design-agent` | 在 `docs/designs/` 下产出或更新长期技术设计；默认不实现业务代码。 |
| `dev-agent` | 依据保存的设计实现 Confirmed Story，并把精确的验证目标交给测试。 |
| `test-agent` | 增加或更新自动化回归覆盖，运行相关检查，报告指标并分类失败。 |
| `review-agent` | 对照 Story、设计、基线和测试审查分支或 PR；默认只报告问题，不改代码。 |

## Skills

| Skill | 做什么 |
| --- | --- |
| `discovery-to-prd` | 把发现阶段的对话和证据转化为初始产品与架构基线。 |
| `prd-to-stories` | 把已批准基线转化为 Features、Stories、路线图、依赖和 Story Test Matrix；也支持增量规划。 |
| `change-triage` | 针对异常行为或变更请求做只读、证据驱动的分类，然后等待确认。 |
| `update-prd` | 已确认需求变化后增量更新已批准基线，不修改 Stories 或应用代码。 |
| `ui-reference-intake` | 分析完整的外部 UI 参考，生成规划输入，不复制原型代码。 |
| `partial-ui-reference-intake` | 用同样的 UI 参考纪律处理单个组件、状态或交互。 |
| `auto-code-orchestration` | 定义 `auto-code-agent` 的证据对账、单 Story 资格判定、pipeline 调用和可选受控合并门禁。 |
| `story-pipeline` | 定义一个 Confirmed Story 或紧密相关批次从分支到 PR 的编排流程。 |
| `story-design` | 定义一个 Story 如何转化为可批准的技术设计。 |
| `story-development` | 定义如何根据 Confirmed Story 和保存的设计实施开发。 |
| `test-and-regression` | 定义 Story 级测试创建、执行、报告和失败分类。 |
| `review` | 定义如何对照需求、设计、架构、决策和测试进行正式审查。 |

## 批准与安全门禁

- 未经批准的基线或存在重大未解决 OQ 时，不生成可实施的 Stories。
- 除非用户明确授权从 `Proposed` 设计开始，否则 Story 的设计必须是 `Approved` 才能编码。
- `change-triage` 和 UI intake 从收集证据开始，而不是从实现开始。
- Pipeline 最多进行三轮开发/测试，再报告失败或阻塞原因。
- 不要为了让测试通过而削弱有效的测试。
- Pipeline 不会自动 merge。人仍然负责审阅和合并 PR。
- `auto-code-agent` 不会绕过 pipeline、受保护分支、required checks 或评审。只有在当次运行获得明确授权并完成证据对账后，它才可以 merge。
- 所需 agent 委派、设计批准、依赖或安全测试环境不可用时，pipeline 会输出 failure report，而不是模拟角色或绕过门禁。

## 接入已有仓库

先保留仓库已有的 `AGENTS.md`、文档、CI、分支策略和测试约定。Discovery 的作用是建立或补齐缺失的基线，而不是抹掉已有工程历史。对于新的变更请求，在决定它是修复、新 Story 还是基线变化前，优先运行 `change-triage`。

建议逐步接入：先建立基线，再规划下一个可独立交付的 Story，经过设计门禁并验证第一次交付后，再扩展到整个 backlog。
