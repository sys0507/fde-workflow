# docling：把各种文档转成 Markdown 或 JSON

> 这份说明给人看，由本工作流包编写，不属于上游内容。Agent 执行时以 [SKILL.md](SKILL.md) 为准；SKILL.md 译自上游英文原文。

用开源工具 Docling 读取 PDF（含扫描件）、Word、PPT、Excel、HTML、图片、音频等，统一转成 Markdown（方便读）或 JSON（保留结构）。可以完全在本机运行。

## 什么时候用

| 情况 | 用什么 |
|---|---|
| 已决定用 Docling，或要处理多种 Office 和 PDF 格式 | 用本 skill |
| 还没定用哪个工具 | `prepare-business-data` |
| 长文档要翻页读、要页码和段落级出处 | `mineru` |
| 复杂表格、公式、印章，且允许用在线服务 | `paddleocr-doc-parsing` |

## 开始前准备

- Python 3.10 以上。本 skill 只有说明，**不会自带安装 Docling**。
- 处理 PDF 时首次会下载模型，留意磁盘和网络。

## 怎样调用

Codex 写 `$docling`，Claude Code 写 `/docling`。可以这样说：

- “把这份 report.pdf 转成 Markdown。”
- “提取这几份 Word 里的表格。”

## 自然语言提示词

复制后直接发给 Codex 或 Claude Code，把 `<尖括号>` 里的内容换成自己的。

**转换文档**

```text
使用 `docling`，在本机把 <文件路径> 转成 Markdown，保存到 <输出目录>。
告诉我转换是否成功、共多少页，表格和图片有没有丢失。
没有安装 Docling 时先告诉我，不要自动安装。
```

**只提取表格**

```text
使用 `docling`，提取 <文件路径> 里的所有表格，保存到 <输出目录>，注明每张表在第几页。
抽查表头、合并单元格和数字，有疑问的单独列出来。
```

## 最常用的命令

```bash
docling report.pdf --to md --output 输出目录
docling report.pdf --to json --output 输出目录

# 不想安装，临时运行
uvx --from docling docling report.pdf --to md --output 输出目录
```

## 按需要选用法

| 需要 | 用法 | 说明文件 |
|---|---|---|
| 转一次，直接看 | 命令行 | `references/cli.md` |
| 批量转换、调参数、写进程序 | Python SDK | `references/python-sdk.md` |
| 只抽几个固定字段 | 结构化抽取（测试版功能） | `references/extraction.md` |
| 切块后给检索用 | 切块与框架接入 | `references/rag.md` |
| 交给远程服务处理 | 服务客户端 | `references/service-client.md` |
| 尽量少装依赖 | docling-slim | `references/slim-packaging.md` |

## 注意

- 转出来几乎是空的、重复或全是乱码，多半是扫描件或复杂版式。改用 OCR 或 `--pipeline vlm` 重试。
- 用远程服务等于把文件发出去，要先得到允许。
- 转换结果不保证和原件完全一致，金额、编号和表格要抽查。

## 和其他 skill 的衔接

通常由 `prepare-business-data` 选定后调用；结果交给检索或本体环节。

## 来源、许可与实测情况

- 上游：docling-project/docling，MIT 许可，见 `UPSTREAM-LICENSE`。固定版本记录在 `prepare-business-data/references/upstream-skills.json`。
- 在本工作流里还没有实际跑过解析。
