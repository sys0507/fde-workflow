# 检查与 Hooks 协议

## Skill、检查脚本与 Hook 的分工

- **Skill**：指导 Agent 理解本轮需求、确定影响范围、修改实现与相关文档，并判断内容是否符合需求。
- **检查脚本**：读取 Agent 事先声明的文件范围和实际检查结果，核对有无漏改、误改、漏验或过期证据；它不会自行理解业务或生成修改方案。
- **Hook**：把调用脚本的动作接到宿主的指定时点。本适配在宿主准备结束一轮回复时接收 `Stop` 事件，Codex 与 Claude Code 使用同一个入口；只有接入配置、加载并信任之后才会自动调用，不是复制 Skill 后就自动生效。

同一个 `scripts/maintenance.py` 提供手动检查命令和 `hook` 事件入口。业务文件及检查命令由项目传入；事件适配覆盖 Codex 与 Claude Code 的 `Stop` 协议（标准输入 JSON 含 `hook_event_name`、`session_id`、`cwd`、`stop_hook_active`；输出 `decision: block` + `reason` 或 `systemMessage`），其他宿主需按其协议另行接入。

## 运行记录

以下路径由脚本相对于 `--project` 解析；该参数指工作区根，不一定是某个应用的源码目录。先读实际文件并确定范围，再把本轮 JSON 通过标准输入交给 `begin`。以下仅演示字段结构：

```sh
python3 <SKILL_DIR>/scripts/maintenance.py begin --project <工作区根> <<'JSON'
{
  "id": "change-existing-behavior",
  "request": "按本轮已确认要求调整现有功能",
  "sources": ["src/feature.py"],
  "documents": [
    {"path": "docs/behavior.md", "action": "update", "reason": "当前行为约定随本轮变更调整"},
    {"path": "README.md", "action": "keep", "reason": "启动与使用方式不受本轮影响"},
    {"path": "docs/verification.md", "action": "update", "reason": "记录本轮真实验证"}
  ],
  "protected": ["inputs/original"],
  "checks": ["behavior-check"],
  "callers": [
    {"direction": "references", "search": "rg -n \"FeatureWidget\" src"},
    {"direction": "targets", "search": "rg -n \"/search\\?q=|api\\.search\\(\" src"}
  ]
}
JSON
```

也可以把同样的 JSON 存成 UTF-8 文件后用 `begin --project <根> --file <文件>` 传入；Windows PowerShell 下必须用 `--file`（PowerShell 5.1 的管道会按本地代码页重新编码，中文变成乱码；脚本检测到乱码会拒绝并提示）。`begin` 在第一次修改文件之前运行，基线才是修改前的状态。

示例中的文件、目录、语言和检查名都必须替换为当前项目的实际范围；不为套用示例创建这些文件。`documents.action` 为 `update` 或 `keep`，两种决定都要写理由。`protected` 只列本轮明确不应改变的已有路径。源文件可预声明尚未存在的新增文件。

`callers` 必填：`references` 是被改文件的引用方（谁在用被改的组件、函数、接口），`targets` 是改动跳向、调用或依赖的目标的所有入口（新增的跳转、调用会给目标多出一个入口，目标原有的其他入口也受关注）。每项写实际的搜索命令；`record` 会把它们预填进验证记录的“共用调用方”一节，运行后把命令与命中行原样贴入。只有一个方向适用，或确实没有共享入口时（`"callers": []`），必须在 `callers_note` 写明理由。

`begin` 会拒绝漏掉验收用例的范围：项目（或其产品工程）已有 `evals/*.json` 时，`documents` 至少要列出一个相关套件并写明 update 或 keep。它还会记下 `data/`、`exports/`、`exchange/`、`outbox/`、`uploads/`、`db/` 里数据文件的内容和写入时间；没有列入范围的数据被改动时 `check` 不通过，改了又改回时给出警告，并写进验证记录。

`begin` 还会做三项提醒（不阻止执行）：声明的实现文件在 15 分钟内已被修改时（整个工程刚复制或检出的不算），提示基线可能不是改前状态，`check` 的“没有变化”与 `record` 的“未变化”随之标注不可信；`run-check` 的命令里有位于项目之外或运行目录内的脚本时，提示其他人无法复核，并在验证记录中标出；`pause` 时仍有既没运行也没登记受阻的必需检查，提示先 `block-check` 再 `pause`。

脚本创建 `.fde/maintenance/runs/<id>.json` 和相应检查输出，并确保 `/.fde/maintenance/` 被项目 `.gitignore` 忽略；项目已存在旧版 `.codex/maintenance/` 且没有 `.fde/maintenance/` 时继续沿用旧路径。它们是本轮执行状态，源码与正式验证记录才是持久交付；无活动变更且正式记录不再依赖其中的唯一证据时才能清理，仍需交付的证据先转存到项目约定位置。相同 ID 不覆盖已有记录。

会话绑定优先显式 `--session-id`，否则依次使用执行环境提供的 `CODEX_THREAD_ID`（Codex）或 `CLAUDE_CODE_SESSION_ID`（Claude Code）。环境变量值必须在目标宿主确认与 Hook 事件的 `session_id` 相同后，才算原生接入通过；缺少绑定时仍可手动执行检查，Hook 不猜测当前任务。

## 执行与收尾

```sh
python3 <SKILL_DIR>/scripts/maintenance.py run-check --project <根> --id <变更ID> --name <检查名> -- <实际命令及参数>
python3 <SKILL_DIR>/scripts/maintenance.py run-check --extra --project <根> --id <变更ID> --name <手动核对名> -- <实际命令>
python3 <SKILL_DIR>/scripts/maintenance.py block-check --project <根> --id <变更ID> --name <检查名> --reason '<环境原因>'
python3 <SKILL_DIR>/scripts/maintenance.py check --project <根> --id <变更ID>
python3 <SKILL_DIR>/scripts/maintenance.py record --project <根> --id <变更ID> --out docs/verification/<主题>.md
python3 <SKILL_DIR>/scripts/maintenance.py record --refresh --project <根> --id <变更ID>
python3 <SKILL_DIR>/scripts/maintenance.py finish --project <根> --id <变更ID> --review '对照需求与当前设计核对了哪些行为'
```

命令以参数数组执行，不经 shell。检查在项目根运行，保存退出状态、输出、声明源文件和额外 `--input <相对路径>` 的指纹。测试脚本、相关配置或数据不在 `sources` 中时，用 `--input` 显式纳入；只更新验证记录不会让已完成的代码检查无故失效。

目录输入内指向项目内的目录链接会追踪目标内容；越出项目或形成循环的链接会报错，不能形成有效收据。

`check` 与 `finish` 还会核对：验证记录“待填写”部分写到的命令（python、node、npm、pytest 等）都有收据，写明“未运行”“推断”“复核”“补测”的除外；本轮标为 completed 的 `tasks.md` 有 `validate_feature_specs.py --require-complete` 的通过收据。`--extra` 用于 `begin` 时没有声明的手动核对，不影响必需检查。

备份与恢复不需要先 `begin`：

```sh
python3 <SKILL_DIR>/scripts/maintenance.py backup --project <根> --name before-delete --path EquipLoan/backend/data
python3 <SKILL_DIR>/scripts/maintenance.py restore --project <根> --name before-delete
```

备份放在 `.fde/backups/<备份名>/`，已加入 `.gitignore`，同名不覆盖；恢复前先核对备份文件的校验值，有损坏就一个文件都不恢复。`backup` 的输出里有可以原样运行的 `restore_command`。

`record` 根据已保存的收据生成验证记录的证据部分，`--refresh` 只更新这部分、保留人工填写的内容，详见 [验证记录与交付证据](verification-record.md)。`block-check` 不运行命令，只记录某项必需检查因环境原因受阻及其原因；补齐环境后用 `run-check` 重新执行即可替换。`check` 读取当前文件和已保存的结果，不重复运行测试。它核对：需要更新的文件确有变化、保留和保护的文件未改变、检查实际执行且成功、检查输入仍有效。内容哈希差异只证明有改动，不证明文档语义正确；`finish --review` 的内容由执行 Agent 在实际审阅后记录。

接入项目 evals 时，`checks` 使用套件中的检查 ID，`--input` 纳入套件、来源规格、测试、数据和配置
（`project-evals` 校验输出的 `effective_inputs`）。多个用例可共用一次有充分断言的检查；在正式验证
记录中建立 eval ID → 检查 ID → 证据的关联。这里仍只记录进程结果与指纹，不解析业务断言，也不把
没有执行的 manual 检查算作通过。纯验收且没有源码变更时使用项目原生检查与验证记录，不虚构维护变更。

等待用户决定时用 `pause --reason <原因>` 标记该变更；继续时用 `resume`。它们只改变运行状态，不改产品规格或验收状态。已完成记录不自动接管下一轮请求；每轮使用新的 ID。

## Hooks

`hook --project <根>` 接收宿主标准输入 JSON，目前只处理 `Stop`：

- 只查当前 `session_id` 绑定的未暂停、未完成变更；无匹配时静默退出，纯讨论不会被拉入维护任务。
- 多个活动变更无法唯一定位、输入损坏或检查异常时报告 `error`，不猜测归属，不当作通过。
- 已知 `fail` 可返回具体文件与原因，请求 Agent 继续处理一次；它延续当前工作，不替 Agent 修改文件。同一问题指纹或 `stop_hook_active` 已设置时只报告，避免反复续跑。
- `not_run` 明确指出未完成的检查，不把它伪装成 `pass`。等待补充信息时应先暂停本轮变更。
- `blocked` 表示检查因环境原因无法运行（由 `block-check` 记录），只报告，不要求 Agent 继续处理；它与行为失败 `fail` 分开。状态优先级为 `error` > `fail` > `blocked` > `not_run` > `pass`。
- `pass` 只表示确定性条件满足；业务语义与页面验看仍属于 Skill 的工作。

Hook 只读业务文件，可写本轮检查缓存。它不执行测试命令、不改写业务文档、不注入通用提示词、不强制规划，也不从聊天全文猜测需求。工作流可先由 Skill 调用检查命令跑通，再连接 Hook。

协议依据 Codex Hooks 官方文档（https://learn.chatgpt.com/docs/hooks）与 Claude Code Hooks 官方文档的 `Stop` 事件说明；两者的输入输出字段以所用版本为准。stdin 协议测试通过不等于目标客户端已经加载、信任并触发 Hooks；原生事件、会话绑定、信任状态必须单独核验并报告。
