# 读取命令与选项

本文件是 `SKILL.md` 中“读取方法”的完整说明。

用本技能 `scripts/session_history.py`，仅依赖 Python 3 标准库；读取 Codex 会话时还需要 PATH 中的 `codex`。命令示例里的 `<skill-dir>` 替换为 `read-session-context` 的目录（`SKILL.md` 所在目录），`THREAD`、`TURN`、`ITEM` 替换为实际 ID（Claude Code 的会话 ID 即会话文件名，轮次 ID 是该轮用户消息的 uuid）；Windows 将 `python3` 换为 `py -3` 或 `python`。

## 平台与列出候选

`--platform auto|codex|claude` 放在子命令之前，默认 `auto`：在 Claude Code 中运行时读 Claude Code 会话，在 Codex 中运行时读 Codex 会话。要跨平台回查（例如在 Claude Code 中查看 Codex 窗口）时显式指定，例如 `session_history.py --platform codex list`。两种来源输出相同的 JSONL 结构；Claude Code 的工具调用映射为 `dynamicToolCall`（含工具名、参数、输出与 `failed`/`completed` 状态），思考内容、注入的元消息和子代理侧链不导出。

```bash
python3 <skill-dir>/scripts/session_history.py list --cwd /absolute/project/path
python3 <skill-dir>/scripts/session_history.py list --title '会话标题片段'
python3 <skill-dir>/scripts/session_history.py list --since '2026-09-28T00:00:00+08:00'
```

`--title` 只筛标题，`--since` 按会话最后更新时间过滤，不是正文搜索或消息日期过滤。返回 `next_cursor` 时仍有候选未列出，可用 `--cursor` 翻页。用户指定归档会话时加 `--archived`（仅 Codex；Claude Code 没有归档列表）；它仅列出归档记录，不会恢复会话。明确跨项目时用 `--all-projects`。列表中标有 `"is_current": true` 的是当前正在进行的会话，接手时排除它。

## 定位与回查

先查看近期轮次建立定位：

```bash
python3 <skill-dir>/scripts/session_history.py read THREAD --limit 6
python3 <skill-dir>/scripts/session_history.py search THREAD --query '权限' --query '角色'
python3 <skill-dir>/scripts/session_history.py show THREAD --turn TURN
python3 <skill-dir>/scripts/session_history.py show THREAD --turn TURN --item ITEM
```

`search` 对一个指定会话做字面检索，多关键词为 OR；默认检索用户和助手的正文，需要检查执行证据时加 `--actions`。返回片段只用于定位。`complete_scan: false` 表示命中上限后停止，不能据此断言别处没有相关讨论；可缩小关键词或提高 `--max-hits`。附件只有引用，未读取附件时不能声称理解了其内容。

`show` 用 `turnId/itemId` 回查原文或工具证据。其 `text` 是 JSON 序列化内容，引用时还原其中的文本转义。若有 `next_offset`，通过 `--offset` 接续；显示片段不能冒充整条消息。它不导出内部推理、Hook 注入文本或未识别的内部条目。

## 完整读取与增量读取

完整或增量读取写入临时文件，以免命令输出上限吞掉中间轮次。临时目录放在工作区内的 `.fde/session-history/` 下（很多环境只允许写工作区）；不要写到工作区外，写入被拒绝时也不要换位置绕过。只执行当前需要的那条读取命令：

```bash
mkdir -p .fde/session-history && history_run_dir=$(mktemp -d .fde/session-history/run.XXXXXX)
python3 <skill-dir>/scripts/session_history.py read THREAD --all --out "$history_run_dir/history.jsonl"
python3 <skill-dir>/scripts/session_history.py read THREAD --after-turn LAST_READ_TURN --out "$history_run_dir/update.jsonl"
rm -rf "$history_run_dir"; rmdir .fde/session-history .fde 2>/dev/null   # 读完清理；rmdir 只删空目录
```

```powershell
# Windows PowerShell（也可把 py -3 换成 python）
New-Item -ItemType Directory -Force .fde/session-history | Out-Null
$run = Join-Path .fde/session-history ("run." + [guid]::NewGuid().ToString("N").Substring(0, 6))
New-Item -ItemType Directory $run | Out-Null
py -3 <skill-dir>/scripts/session_history.py read THREAD --all --out "$run/history.jsonl"
# 读完清理：先删本次目录，再删变空的 session-history 与 .fde（里面有别的内容就保留）
Remove-Item -Recurse -Force $run
foreach ($d in ".fde/session-history", ".fde") { if ((Test-Path $d) -and -not (Get-ChildItem $d -Force)) { Remove-Item $d } }
```

工作区是 git 仓库时确认 `.fde/` 已在 `.gitignore` 中；没有 git 的工作区跳过这项检查。原会话是来源；临时文件是可重建副本，只为本次分段读取存在，不放入仓库，不建立全局聊天副本库。整理和原文核对完成后清理本次创建的目录及因此变空的父目录；用户明确要求保留交接文件时才保存派生文件，并标明来源与覆盖范围。

## 输出格式与覆盖范围

JSONL 每行是一条 `session`、`turn` 或 `coverage` 记录。轮次按**新到旧**输出，轮内条目保留原顺序。分块阅读临时文件时按完整记录和条目拆分，不只看文件头尾；遇到单行过长，用 Python 解析后分段展示完整消息。只有已经实际阅读的内容才能进入结论。用户要求完整接手时读完约定范围；专题回查可以选择相关部分，但注明未阅读范围。

检查末尾 `coverage` 和命令退出码：

- `read.complete_history: true` 才代表该文件从最新轮一直读取到历史起点；从旧页开始的结果不会标为完整历史。
- `scope_complete: false`、错误、输出截断或未读完导出文件都不能称为“已了解全部上下文”。保留 `next_cursor` 继续读取。
- `checkpoint` 包含来源会话和首次读取页的末轮 ID。把它保留在当前窗口的接手结果中，不同窗口分别维护各自进度。旧页续读不替换最新检查点。
- 增量会**包含上次末轮**，用来补齐当时的进行中输出；对照前次内容判断新增，不能把重叠条目再次当作新工作。锚点不存在时明确说明，重新选择范围。
- 正在工作的来源会话不是原子快照；说明读取时点与进行中状态，需要最新进展时再增量读取。
