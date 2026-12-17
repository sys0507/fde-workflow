<!-- 译自上游 google/langextract 的 skills/langextract-usage/README.md（Apache-2.0，见 UPSTREAM-LICENSE），正文已改为中文。在本工作流包中请用包根的安装脚本，不必按本页操作。 -->

# langextract-usage — Agent Skill

本目录是一个 [Agent Skill](https://agentskills.io) 的源文件，教 AI 编程助手正确使用 LangExtract。它遵循开放的 Agent Skills 格式（带 YAML frontmatter 的 `SKILL.md`，可选的 `references/`、`examples/`）。

任何工具都**不会**从这里的 `skills/` 路径自动发现本目录。要使用它，把目录复制或链接到所用工具读取 skill 的路径。

## 启用

选择工具，然后安装到项目范围（只对本仓库有效）或用户范围（对所有项目有效）。下面的路径是依据各工具 2026 年文档的**典型示例**；有些工具（Copilot、Codex）会扫描多个路径，文档列出的任何位置都可以。工具有变化时，以链接中的文档为准。

项目范围的路径相对于工作区/仓库根目录，复制或链接命令也在那里运行。

| 工具 | 项目范围路径（示例） | 用户范围路径（示例） |
|---|---|---|
| [Google Antigravity](https://antigravity.google/docs/skills) | `.agents/skills/langextract-usage/` | `~/.gemini/antigravity/skills/langextract-usage/` |
| [Anthropic Claude Code](https://code.claude.com/docs/en/skills) | `.claude/skills/langextract-usage/` | `~/.claude/skills/langextract-usage/` |
| [OpenAI Codex](https://developers.openai.com/codex/skills) | `.agents/skills/langextract-usage/` | `~/.agents/skills/langextract-usage/` |
| [GitHub Copilot](https://docs.github.com/en/copilot) | `.github/skills/langextract-usage/` | `~/.copilot/skills/langextract-usage/` |

说明：
- **Antigravity** 为了向后兼容也识别旧的 `.agent/skills/`（单数）；新安装应使用 `.agents/skills/`（复数）。
- **Copilot** 在项目范围也接受 `.claude/skills/` 或 `.agents/skills/`，在用户范围也接受 `~/.claude/skills/` 或 `~/.agents/skills/`。
- **Codex** 从当前目录向上直到仓库根扫描 `.agents/skills/`，因此项目范围的安装在任何子目录都有效。
- 因此，项目范围的 `.agents/skills/langextract-usage/` 会同时在 Antigravity、Codex 和 Copilot 中启用本 skill。

### 复制（静态安装）

```bash
cp -R skills/langextract-usage <tool-skill-path>
```

### 链接（跟随本仓库更新）

```bash
ln -s "$(pwd)/skills/langextract-usage" <tool-skill-path>
```

### 其他工具

- **上面没有列出、但兼容 Agent Skills 的工具**：按其文档把本目录设为 skill 来源。
- **使用自己指令格式的工具**（例如 Cursor 的 `.cursor/rules/`、Windsurf 的 `.windsurf/rules/`、Aider 的 `CONVENTIONS.md`）：把 `SKILL.md` / `references/*.md` 中相关的部分复制到该工具的约定位置。内容可以通用，只是启用方式不同。

启用之后，如果工具不会自动发现变化，重启 Agent 会话。

## 内容

- `SKILL.md`：入口，包含安装、基本用法、主要参数、使用结果和常见问题
- `references/providers.md`：Gemini、OpenAI、Ollama、`ModelConfig`、自定义服务插件
- `references/resolver-params.md`：调整模糊对齐
- `references/prompt-validation.md`：`PromptValidationLevel` 的细节
- `examples/`：可运行的脚本（`basic_extraction.py`、`relationship_extraction.py`、`multiple_documents.py`）

## 维护

修改面向用户的 LangExtract API（导入、`lx.extract()` 参数、解析或校验行为）时，请在同一个 PR 中更新本目录受影响的文件。发现不一致时，请提交 issue 或 PR。
