# EvoOntology（evo-semantic MCP）接入说明

`build-ontology`、`explore-ontology`、`evolve-ontology` 三个 skill 通过 `evo-semantic` MCP 工具工作。本目录是该 MCP 服务的本地运行包：只依赖 Python 3 标准库，不需要 `pip install`，也不联网。

| 内容 | 位置 |
|---|---|
| MCP 服务 | `evoontology/runtime/mcp_server.py` |
| 启动脚本 | `scripts/launch_evo_semantic_mcp`（macOS/Linux）、`scripts/launch_evo_semantic_mcp.cmd`（Windows） |
| 本包改动 | `evoontology/visualization/template.html`：中英双语页面改为只有中文；`renderer.py`：Schema 页的说明文字译成中文 |
| 许可 | `LICENSE`（MIT）；三个 skill 各自保留 `UPSTREAM-LICENSE` |
| 上游 | `ruc-datalab/EvoOntology`，固定提交 `f64413dae88d88645b1f2c069cf4e17308ad0f89` 的 `plugins/evoontology-codex/` |

启动脚本强制 UTF-8，按顺序寻找 Python：环境变量 `EVO_ONTOLOGY_PYTHON` → Codex 自带运行时 → `python3` / `py -3` / `python`。业务本体工作区（`.evoontology/`）放在产品工程内，与本运行包分开。

## 安装位置

使用包根的安装脚本时，本目录会随 skills 一起放到工作区的 `.agents/vendor/evoontology/`（Codex）或 `.claude/vendor/evoontology/`（Claude Code）。下文用 `<VENDOR>` 指实际位置的绝对路径。macOS/Linux 首次使用前确认启动脚本可执行：`chmod +x <VENDOR>/scripts/launch_evo_semantic_mcp`。

## Codex

在 `~/.codex/config.toml` 中登记（较新版本也支持受信任项目的 `.codex/config.toml`，以所用版本官方文档为准）：

```toml
[mcp_servers.evo-semantic]
command = "<VENDOR>/scripts/launch_evo_semantic_mcp"

# Windows：
# command = "cmd"
# args = ["/c", "<VENDOR>\\scripts\\launch_evo_semantic_mcp.cmd"]
```

或使用命令：`codex mcp add evo-semantic -- <VENDOR>/scripts/launch_evo_semantic_mcp`。

## Claude Code

在工作区根的 `.mcp.json` 中登记（项目级，可随工作区共享）：

```json
{
  "mcpServers": {
    "evo-semantic": {
      "command": "<VENDOR>/scripts/launch_evo_semantic_mcp",
      "args": []
    }
  }
}
```

Windows 写作 `"command": "cmd", "args": ["/c", "<VENDOR>\\scripts\\launch_evo_semantic_mcp.cmd"]`。也可以使用命令：`claude mcp add --scope project evo-semantic -- <VENDOR>/scripts/launch_evo_semantic_mcp`。项目级 MCP 首次加载时需要用户在 Claude Code 中确认信任。

## 核对是否接入

- 新开会话后，确认工具列表中出现 `evo-semantic` 的工具（如 `visualize_ontology`、`publish_ontology_build`）。只有配置文件存在、而会话中没有这些工具时，不能宣称已接入。
- 需要排查启动问题时设置 `EVO_ONTOLOGY_DEBUG=1`，日志写入系统临时目录的 `evo-semantic-launch.log`。
- 2026-11-30 在 Windows 上通过 `launch_evo_semantic_mcp.cmd` 以 stdio 完成 `initialize` 与 `tools/list`，返回 29 个工具；未在 Codex 或 Claude Code 会话中做端到端的本体构建验证。

## 展示结果

`presentation:"codex"` 沿用上游名称，实际只是启动本机回环预览服务并返回 `browser_url`，任何带浏览器工具的宿主都可以打开；没有浏览器工具时用 `presentation:"external"` 打开系统浏览器，或直接给出 `html_path`。详见三个 skill 中的 Presentation 段落。
