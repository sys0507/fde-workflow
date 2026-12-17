# build-fde-project：新项目的起点

> 这份说明给人看。Agent 执行时以 [SKILL.md](SKILL.md) 为准；两者不一致时，以 SKILL.md 为准并更新本文件。

给一个还没有源码的新项目建好工作区和工程骨架，再按你的授权继续推进到 PRD、规格、Feature 和实现。它保证一件事：第一行产品代码之前，需求依据和规格已经存在。

## 什么时候用

| 情况 | 用什么 |
|---|---|
| 空目录，或只有客户资料、没有实质源码 | 用本 skill |
| 已经有能运行的源码 | `maintain-project`；系统陌生时先 `understand-existing-system` |
| 只想把想法写成 PRD，还不开发 | `product-prd` |
| PRD 和总规格都已确认，只想拆 Feature | `feature-spec-planning` |

## 开始前准备

- 工作区位置：放 `Raw/` 的那一层目录。
- 产品工程目录名：字母开头，只含字母、数字、`-`、`_`，例如 `OrderAssistant`。
- 产品名称（没定可以先用目录名，标“待定”）和一句话定位。
- 需要哪些源码目录：默认 `frontend/` 和 `backend/`，可以省掉一个。
- 这次授权到哪一步：只搭骨架、做到规划，还是做完某个 Feature。
- 同级目录要有 `product-prd`、`product-spec`、`feature-spec-planning`、`project-evals`：初始化脚本要用其中的模板，后面的步骤也会调用它们。

## 怎样调用

Codex 写 `$build-fde-project`，Claude Code 写 `/build-fde-project`。可以这样说：

- “新建一个订单协同助手项目，工程名 OrderAssistant，先只搭骨架。”
- “从 Raw 里的资料开始，做到第一个 Feature 验收通过为止。”

## 自然语言提示词

复制后直接发给 Codex 或 Claude Code，把 `<尖括号>` 里的内容换成自己的。

**只搭骨架**

```text
使用 `build-fde-project`，在当前工作目录下新建产品工程 <工程目录名>，
产品名称是 <产品名称>，一句话定位是 <定位>。
需要 <frontend/ 和 backend/ / 只要 backend/>。
先只搭好目录和文档模板，保留已有文件，不写产品代码。
```

**从资料做到第一个功能**

```text
使用 `build-fde-project`，根据 Raw/ 里的资料新建产品工程 <工程目录名>，
依次完成 PRD、总规格和功能拆分，再实现第一个功能并通过验收。
会改变产品行为的问题先问我，没确认之前不写产品代码。
第一个功能验收通过就停，不要自动做下一个。
```

**确定整体架构**

```text
使用 `build-fde-project`，根据已确认的 PRD、总规格、功能清单和技术选型，
写好 docs/architecture/architecture.md。
说明前后端、数据、接口和运行方式怎样配合，没定的地方列出来问我。
我确认后再标为已确认。先不写产品代码。
```

**开始写代码**（第一个功能。工程里已经有能运行的代码后，换成 `maintain-project`）

```text
使用 `build-fde-project`，<功能编号> 的 spec.md、plan.md、tasks.md 已经准备好，开始实现。
先运行开工前校验，通过后按 tasks.md 的顺序写代码。
每个任务真的验证过才打勾，再用 `project-evals` 执行验收并记录结果。
只做这一个功能，不部署、不发布。
```

## 它会怎么做

1. 确认工作区和产品工程的位置，运行初始化脚本建骨架。已有文件一律保留，不覆盖。
2. 用 `product-prd` 写 PRD，把要点给你看一次，你同意后才写产品代码。有问题还没答案时，单独标出来，其余照常做。
3. 用 `product-spec` 写跨功能的总规格，用 `feature-spec-planning` 拆 Feature。
4. 定架构；涉及检索或 Agent 编排时用两个选型 skill。
5. 只实现你授权的 Feature；有前端时，先定业务名称、页面结构和导航，再写页面。
6. 用 `project-evals` 执行验收，通过后更新任务状态。做完授权范围就停，不自动开始下一个 Feature。

## 会得到什么

```text
<工作区根>/
├── Raw/                      客户原件，只读
├── AGENTS.md  CLAUDE.md      工作区入口（CLAUDE.md 只有一行 @AGENTS.md）
└── <产品工程>/
    ├── frontend/  backend/
    ├── docs/PRD.md
    ├── docs/specs/product-spec.md、feature-map.md
    ├── docs/architecture/architecture.md
    ├── docs/verification/
    └── README.md  AGENTS.md  CLAUDE.md
```

刚初始化时，这些文档是模板。骨架建好不等于项目完成。

## 需要你决定的事

- 目标用户、核心流程、范围、优先级和验收。
- 品牌、Logo、配色：只用你或客户明确给出的，默认一律不加。
- 部署、付费调用、对外发送：执行前都会单独确认。

## 脚本

Windows 把 `python3` 换成 `py -3` 或 `python`。

```bash
python3 <skill目录>/scripts/init_project.py "<工作区根>/<工程名>" --product-name "<产品名称>" --summary "<一句话定位>"
```

| 参数 | 作用 |
|---|---|
| `--without frontend` / `--without backend` | 不建这个源码目录，可重复 |
| `--no-workspace-entry` | 不创建工作区级的 `Raw/`、`AGENTS.md`、`CLAUDE.md` |
| `--dry-run` | 只报告会做什么，不写入 |

## 和其他 skill 的衔接

- 下一步：资料齐了用 `normalize-project-requirements`，业务说不清用 `understand-business`。
- 它是“串联者”：PRD、规格、验收分别由对应 skill 完成，它负责顺序和停止点。

## 限制与实测情况

- 初始化脚本有单元测试。试用“从资料做到第一个功能验收”修订后在 Claude Code 上通过，Codex 停在 PRD 草稿。小工具的文档仍然偏多。
- 2026-11-30 的一次试用中，它曾在已有工程的目录里另建了一套平行工程。之后补了“先列顶层目录、先搜已有工程”的规则，后来的复测没有再出现。开始前仍建议你告诉它工作区里已有什么。

## 目录内容

| 文件 | 内容 |
|---|---|
| `scripts/init_project.py` | 初始化脚本，测试在 `scripts/tests/` |
| `assets/AGENTS.template.md`、`WORKSPACE-AGENTS.template.md` | 工程级与工作区级的入口模板 |
| `assets/ROUTING.snippet.md` | “什么情况用哪个 skill”路由规则，安装脚本也用它 |
| `assets/README.template.md`、`architecture.template.md` | 工程 README 与架构文档模板 |
