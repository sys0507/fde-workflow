# mineru：读长文档、扫描件，并给出处

> 这份说明给人看，由本工作流包编写，不属于上游内容。Agent 执行时以 [SKILL.md](SKILL.md) 为准；SKILL.md 译自上游英文原文。

用命令行工具 MinerU 解析 PDF、扫描件、图片和 Office 文件。长处是可以一页一页接着读，每段内容都有固定的定位，引用时能说清“第几页第几块”。默认在本机处理。

## 什么时候用

| 情况 | 用什么 |
|---|---|
| 扫描件、长文档、表格和公式多，并且要准确出处 | 用本 skill |
| 还没定用哪个工具 | `prepare-business-data` |
| `.txt`、`.md` 这类纯文本 | 直接读，不用解析 |

上游说明写着“优先使用 MinerU”。在本工作流里，以 `prepare-business-data` 定下的路线为准。

## 开始前准备

- MinerU 4.x，Python 3.10 到 3.14。本 skill 只有说明，需要另外安装：

```bash
uv tool install --python 3.12 "mineru>=4.0,<5"
mineru version --json
```

- 想要正式阅读质量，还要下载模型并启用本地解析服务。下载和改配置前，Agent 会先问你。

## 怎样调用

Codex 写 `$mineru`，Claude Code 写 `/mineru`。可以这样说：

- “读一下这份扫描合同，质保期是多久？标出在哪一页。”
- “接着往下读。”

## 自然语言提示词

复制后直接发给 Codex 或 Claude Code，把 `<尖括号>` 里的内容换成自己的。

**读文档并回答**

```text
使用 `mineru`，在本机读取 <文件路径>，回答：<问题>。
注明答案在第几页。文档没写的就说没写，没读到的部分也告诉我。
不要使用远程解析，不要上传文件。
```

**处理扫描件**

```text
使用 `mineru`，把扫描件 <文件路径> 识别成文字，按页给我。
先告诉我本机能用哪些质量档位、各有什么差别，由我选。
需要下载模型或改配置时先问我。识别不清的地方标出来。
```

## 常用命令

```bash
mineru parse "合同.pdf" --json                               # 第一次读
mineru read "doc:ab12cd3/tier:standard/page:4"              # 按定位接着读
mineru read "doc:ab12cd3/tier:standard/page:4" --format image   # 看这一页的图
mineru search "违约金" --min-tier basic --json               # 在已解析的文档里搜
mineru server status --json                                 # 看服务状态和可用档位
```

## 四档质量

| 档位 | 适合 | 模型下载 |
|---|---|---|
| `flash` 极速 | 预览、建索引，不能当正式阅读结果 | 不需要 |
| `basic` 基础 | 普通电脑本地阅读 | 约 0.8 GB |
| `standard` 标准 | 日常阅读和复杂文档，默认首选 | 约 2–3 GB |
| `advanced` 高级 | 特别难的文档，最慢 | 同 `standard` |

Office、HTML、CSV 等格式只有 `flash` 档；PDF 和图片四档都支持。

## 需要你决定的事

- **能不能上传**：只有加 `--remote` 才会上传，每次都要你同意。涉密、合同、医疗、财务类文件默认留在本机。
- 质量档位不可用时，选哪条路：下载模型、接受低质量、上传，还是换工具。它会停下来等你选。
- 匿名使用统计：可以用 `mineru telemetry disable` 关闭。

## 和其他 skill 的衔接

通常由 `prepare-business-data` 选定后调用。它只负责读文档，不是检索系统。

## 来源、许可与实测情况

- 上游：opendatalab/MinerU，许可为 Apache-2.0 加附加条款（MinerU Open Source License），见 `UPSTREAM-LICENSE`。对外提供在线服务时要注明使用了 MinerU；用户量或收入超过许可里写的规模时，要另外取得商业许可。固定版本记录在 `prepare-business-data/references/upstream-skills.json`。
- 在本工作流里还没有实际跑过解析。

## 目录内容

`docs/next/page-ranges.md` 是上游关于页码范围写法的说明。
