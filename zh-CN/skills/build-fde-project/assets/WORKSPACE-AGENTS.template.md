# AGENTS.md（工作区入口）

本目录是项目工作区，不是产品源码。Codex 直接读取本文件；Claude Code 通过同目录 `CLAUDE.md` 中的 `@AGENTS.md` 导入本文件。

## 目录

- `Raw/`：客户原始资料，只读。保留原文件名与内容，不在此写入派生文档。
- `{{PROJECT_DIR_NAME}}/`：产品工程（{{PRODUCT_NAME}}）。产品相关的规则、文档与源码都在其中。
- `.agents/skills/`、`.claude/skills/`：本工作流的 skills（按所用平台安装）。

## 工作方式

- 处理产品需求、规格、开发、验收或交付前，先读取 `{{PROJECT_DIR_NAME}}/AGENTS.md`，按其中的资料入口与开发规则执行。
- 派生文档写入 `{{PROJECT_DIR_NAME}}/docs/`；不改写 `Raw/` 中的原件。

{{ROUTING_RULES}}
