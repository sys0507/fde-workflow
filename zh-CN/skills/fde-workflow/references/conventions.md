# FDE 工作流通用约定

本文件是整套 FDE skills 共用的约定：平台适配、目录布局、编号链、状态词汇、阶段依赖和通用原则。各 skill 只写自己的职责，涉及这些共用规则时以本文件为准。项目自己的有效约定（已有目录、命名、品牌或 UI 规范）优先于这里的默认值。

## 1. 平台适配：Codex 与 Claude Code

同一份 `SKILL.md` 同时供两个平台使用。正文用中性写法，“Agent”指当前执行任务的编程助手；提到某个 skill 时写其名称，例如“使用 `product-prd`”，由当前平台用自己的方式调用。

| 事项 | Codex | Claude Code |
|---|---|---|
| 项目级 skill 位置 | `<工作区根>/.agents/skills/<name>/` | `<工作区根>/.claude/skills/<name>/` |
| 用户级 skill 位置 | `~/.agents/skills/`（以所用版本官方文档为准） | `~/.claude/skills/` |
| 显式调用 | `$<name>`，或在 skills 菜单中选择 | `/<name>` |
| 自动匹配 | 依据 `description` | 依据 `description` |
| 界面元数据 | `agents/openai.yaml`（仅 Codex 读取） | 不需要；忽略该目录 |
| 项目指令文件 | `AGENTS.md`（从仓库根沿路径加载到工作目录） | `CLAUDE.md`；本工作流让它只含 `@AGENTS.md` 导入 |
| 结束检查 Hook | 项目 `.codex/hooks.json` 的 `Stop` | 项目 `.claude/settings.json` 的 `hooks.Stop` |
| MCP 配置 | `~/.codex/config.toml` 的 `[mcp_servers.<name>]`，或 `codex mcp add` | 项目 `.mcp.json`，或 `claude mcp add --scope project` |
| 当前会话 ID | 环境变量 `CODEX_THREAD_ID` | 环境变量 `CLAUDE_CODE_SESSION_ID`；Hook 输入中的 `session_id` |
| 历史会话 | `codex app-server` 只读接口 | `~/.claude/projects/<编码后的工作目录>/<会话ID>.jsonl`（`CLAUDE_CONFIG_DIR` 可改根目录） |
| 浏览器验看 | Codex 内置 Browser | 桌面版内置浏览器、Chrome 扩展或 Playwright 等浏览器 MCP |

规则：

- **`AGENTS.md` 是唯一的项目指令事实源。** 需要 Claude Code 时，同目录 `CLAUDE.md` 只写一行 `@AGENTS.md`；已有 `CLAUDE.md` 时在其中补这一行导入，不复制正文，不维护两份会分叉的规则。
- 同一工作区同时使用两个平台时，用包根的安装脚本把 skills 装入 `.agents/skills/`，并让 `.claude/skills/` 链接或复制同一份（见包根 `README.md`）。不手工维护两份不同版本。
- 平台专属的配置（Hooks、MCP、会话读取）只在用户要求接入时写入，并分别报告“文件已配置”“脚本已验证”“宿主原生触发已验证/未验证”。
- 不修改全局指令（`~/.codex/AGENTS.md`、`~/.claude/CLAUDE.md`）和用户级配置，除非用户明确要求。
- Agent 在哪个目录启动，决定哪些项目级 skill 与指令被自动发现。推荐在**工作区根**启动；只在产品工程内启动时，改用用户级安装或在产品工程内另装一份。

## 2. 目录布局：工作区根与产品工程根

```text
<工作区根>/                       # 启动 Agent 的位置；不是产品源码
├── AGENTS.md                     # 工作区入口：产品工程在哪里、原件在哪里
├── CLAUDE.md                     # 仅 @AGENTS.md
├── .agents/skills/  .claude/skills/   # 本工作流 skills（按平台安装）
├── .agents/vendor/  .claude/vendor/   # skills 引用的本地方法资料与运行包
├── Raw/                          # 客户原件，只读
│   └── confirmed-requirements/{customer-requirements,communication-records,business-agreements}/
├── Data/                         # 可选：客户提供的业务数据，只读
└── <产品工程>/                    # 新建项目或接手的已有源码仓库
    ├── AGENTS.md  CLAUDE.md  README.md
    ├── docs/                     # 全部派生文档（见下表）
    ├── evals/                    # 验收用例定义（按需）
    └── <源码目录>                 # 新项目默认 frontend/ backend/；已有项目保留真实结构
```

- 小项目或纯探索阶段可以“单根”：工作区根即产品工程根，`docs/` 放在同一处。
- 派生文档写入产品工程的 `docs/`。产品工程尚未建立时，可先写到工作区根 `docs/`；建立工程后一次性移动，并同步入口链接，不保留两份当前版本。
- 用户指定的路径和项目已有的同用途入口优先；不因默认值改变而迁移已有产物。

### `docs/` 目录与负责 skill

| 路径 | 负责 skill | 阶段 | 内容 |
|---|---|---|---|
| `docs/01_normalize-project-requirements/` | `normalize-project-requirements` | Step 1 | 已有客户资料规范化后的三类正文与索引 |
| `docs/01_business-understanding/` | `understand-business` | Step 1 | 追问形成的 FDE 理解稿（与上一项同属“01 需求资料”，可并存） |
| `docs/existing-system/` | `understand-existing-system` | Step 1 | 现有系统现状参考资料 |
| `docs/02_requirement-playground/` | `review-project-requirements` / `playground` | Step 1 | 痛点—功能—效果看板（FDE 自查） |
| `docs/03_prototype-design/` | `build-frontend-prototype` | Step 1 | 原型整体设计、场景与验看记录 |
| `docs/04_frontend-prototype/` | `build-frontend-prototype` | Step 1 | 可点击原型源码（与客户对齐） |
| `docs/PRD.md` | `product-prd` | Step 2 | 唯一产品级需求 |
| `docs/specs/product-spec.md` | `product-spec` | Step 2 | 跨 Feature 总规格 |
| `docs/architecture/` | 选型 skills + FDE 讨论 | Step 2–3 | 技术架构与选型决定 |
| `docs/specs/feature-map.md`、`docs/specs/FNNN-<slug>/` | `feature-spec-planning` | Step 2–3 | Feature 边界与三件套 |
| `docs/data-classification/` | `classify-project-data` | Step 1–3 | 数据分类方案与索引 |
| `docs/data-preparation/` | `prepare-business-data` | Step 3 | 数据预处理方案、清单与质量记录（大体积产物另存并忽略） |
| `evals/` | `project-evals` | Step 3–4 | 验收用例 |
| `docs/verification/` | `project-evals` / `maintain-project` | Step 3–4 | 真实验证记录 |
| `docs/delivery/` | `deliver-project` | Step 4 | 交付材料与清单 |

编号 01–04 只用于“需求资料 → 看板 → 原型设计 → 原型工程”这条顺序链；其他目录按用途命名，避免编号冲突。

### 运行时临时目录

`maintain-project` 和 `project-evals` 的运行记录写入指定根下的 `.fde/`，并自动加入 `.gitignore`。已有项目若已使用旧路径 `.codex/maintenance/` 或 `.codex/project-evals/`，继续沿用旧路径，不强制迁移。临时目录不是事实源；需要交付的证据先转存到 `docs/verification/`。

## 3. 编号链与状态

```text
客户原件 → 需求资料索引 → PRD: REQ-001 / NFR-001 / AC-001
→ Product Spec: PSC-001 → Feature Map: F001 → Feature Spec: AC-F001-001
→ tasks: T001 → evals/F001.json（用例 ID）→ docs/verification（证据）→ docs/delivery
```

| 对象 | 状态 |
|---|---|
| PRD、Product Spec、Feature Map、Architecture | `draft` → `confirmed` |
| Feature `spec.md` / `plan.md` | `draft` → `ready` |
| `tasks.md`、Map 行 | `planned` → `in-progress` → `completed` |
| 开放问题 OQ | 待确认 / 处理中 / 已解决 / 已关闭（也接受 open / closed） |
| 检查结果 | `pass` / `fail` / `not_run` / `blocked` / `stale` / `error` |

编号稳定：已有 ID 不重排、不回收；删除或替换要保留变更记录。

## 4. 阶段之间的依赖（按条件衔接，不按图示顺序硬性排队）

- Feature 拆分需要：PRD 与 Product Spec 已确认（只讨论拆分时可基于草稿，但要标明假设）。
- Feature `plan.md` / `tasks.md` 需要：真实代码上下文和已明确的架构决定。新项目可以先确认 Map 与 Feature Spec，架构收敛后再补 Plan/Tasks。
- 验收用例需要：Feature AC 已明确；不需要 Plan 或实现先存在。
- 实现需要：本 Feature 三件套通过 ready 校验，且在用户授权范围内。
- 交付需要：本轮范围的验证记录真实存在；未通过、未运行和受阻都保留原状态。
- 反馈回流：只影响实现 → Plan/Tasks；只影响一个 Feature 的行为 → 该 Feature Spec；影响共享对象或状态 → Product Spec；影响范围或验收 → PRD。先改上游，再同步下游。

## 5. 运行脚本

- 脚本只依赖 Python 3.10+ 标准库（个别验证器的额外依赖在各自 skill 中说明）。
- 命令示例写作 `python3`；Windows 上使用 `py -3` 或 `python`。
- 脚本按 UTF-8 读写文件与标准输入输出，Windows 下无需额外设置。
- `<SKILL_DIR>` 指实际加载的 `SKILL.md` 所在目录；不要假设固定安装路径。

## 6. 通用工作原则

1. **事实身份分离**：客户事实、FDE 陈述、模型推断、拟议方案、已确认决定分别标注；不补造访谈、指标、批准或专家意见。沉默、“先放着”、推荐未被采纳前都不算确认。
2. **按需读取**：`AGENTS.md` → 索引 → 相关正文 → 原件；不为开始讨论而通读全部资料。
3. **原件只读，产物分离**：原件留在 `Raw/`、`Data/`，派生产物写入产品工程，输出不回写输入目录。
4. **单一事实源**：每类信息只有一个权威文档，其他地方引用；修改当前描述，不在末尾追加相互矛盾的结论。
5. **稳定编号，增量合并**：不覆盖已有文件，不重排已有 ID。
6. **授权内执行，完成即停**：确认看实际语义，不要求特定口令；计费调用、外部写入、上传、部署、安装大依赖需明确授权；完成本次范围后停止，不自动开始下一个 Feature。
7. **不可逆外部操作单独确认**：生产发布、对外发送消息或文件、删除数据、付费调用、写入外部系统，即使用户在请求中已经提到，也在执行前单独确认一次——说明将执行的内容、已知业务影响、回滚或补救方式，得到明确同意后才执行；确认只对这一次有效。可逆的准备工作（修改、测试、预发布验证）先完成。
8. **证据驱动完成**：结构校验、编译成功、HTTP 200、文件存在都不等于业务验收；只有真实检查通过才更新完成状态。
9. **带建议的逐个追问**：能查到的事实自己查；每轮推进一个关键决定，给出推荐与理由。
10. **方法与事实分离**：通用方法写进 skill；客户事实、专属业务规则、品牌与命名约定写进项目资料或项目 `AGENTS.md`。skill 不内置任何客户、品牌、Logo 或产品名。
