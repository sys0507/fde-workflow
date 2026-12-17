# paddleocr-doc-parsing：在线解析复杂版面

> 这份说明给人看，由本工作流包编写，不属于上游内容。Agent 执行时以 [SKILL.md](SKILL.md) 为准；SKILL.md 译自上游英文原文。

用 PaddleOCR 的官方接口解析 PDF 和图片，擅长表格、公式、印章、图表和多栏排版，输出 Markdown 和 JSON。

**它会把文件发到在线服务。** 这不是离线方案。

## 什么时候用

| 情况 | 用什么 |
|---|---|
| 发票、财报、论文等复杂版面，并且允许上传 | 用本 skill |
| 文件不能外发 | `mineru` 或 `docling` 的本地方式 |
| 还没定用哪个工具 | `prepare-business-data` |

PaddleOCR 也可以本地部署，但那是另一条路线，不在本 skill 里。

## 开始前准备

1. 确认这些文件**允许外发**，个人信息怎么处理也已经定好。
2. 安装 `paddleocr` 命令行。
3. 由你自己设置环境变量 `PADDLEOCR_ACCESS_TOKEN`。不要把令牌发到对话里。

## 怎样调用

Codex 写 `$paddleocr-doc-parsing`，Claude Code 写 `/paddleocr-doc-parsing`。可以这样说：

- “这张发票可以上传，帮我提取表格。”

## 自然语言提示词

复制后直接发给 Codex 或 Claude Code，把 `<尖括号>` 里的内容换成自己的。

**解析复杂版面**

```text
使用 `paddleocr-doc-parsing`，解析 <文件路径>，提取表格、公式和正文，
结果保存到 <输出目录>。
这份文件已确认可以上传到在线服务。只上传这一份，不要处理其他文件。
令牌已经设在环境变量里，不要显示出来。
```

**只处理部分页面**

```text
使用 `paddleocr-doc-parsing`，只解析 <文件路径> 的第 <页码范围> 页。
上传前先告诉我会发送哪些内容，等我确认后再执行。
```

## 常用命令

```bash
paddleocr api --model_type doc_parsing --file_path "./report.pdf" --output result.json --save_resources ./resources
paddleocr api --model_type doc_parsing --file_path "./large.pdf" --page_ranges "1-5,10"
```

平整清晰的扫描件或截图，可以加 `--use_doc_unwarping False --use_doc_orientation_classify False` 提速。拍照、弯曲或方向不定的不要加。

## 会得到什么

每页的 Markdown 文本、图片链接和版面图，保存为 JSON。

## 常见问题

| 现象 | 原因 |
|---|---|
| 认证失败 | 令牌没设置或已失效 |
| 额度不足、请求过快 | 达到接口限制 |
| 没有识别到内容 | 空白页，或图片里没有可识别的文字 |

## 和其他 skill 的衔接

由 `prepare-business-data` 选定后调用。费用和额度会变，用之前看当时的官方说明。

## 来源、许可与实测情况

- 上游：PaddlePaddle/PaddleOCR，Apache-2.0 许可，见 `UPSTREAM-LICENSE`。固定版本记录在 `prepare-business-data/references/upstream-skills.json`。
- 在本工作流里还没有实际调用过。
