<div align="center">

<a href="README.md"><img src="https://img.shields.io/badge/English-switch%20to%20English-0f1b3d?style=for-the-badge" alt="English"></a>
<a href="README.zh-CN.md"><img src="https://img.shields.io/badge/%E7%AE%80%E4%BD%93%E4%B8%AD%E6%96%87-%E5%BD%93%E5%89%8D-2bb5a0?style=for-the-badge" alt="简体中文（当前）"></a>

<br><br>

<img src="docs/assets/fde-workflow-cover.jpg" alt="FDE Workflow：从客户需求到经过测试的软件。定义、开发、验证、交付。27 个 skill，支持 Codex 和 Claude Code。" width="820">

<br>

**27 个 Agent skill，把企业 AI 项目从客户需求一路做到经过测试、可以交付的软件，同时支持 Codex 和 Claude Code。**

<a href="https://github.com/sys0507/fde-workflow/releases/latest/download/fde-workflow-zh-CN.zip"><img src="https://img.shields.io/badge/%E4%B8%8B%E8%BD%BD-%E4%B8%AD%E6%96%87%E7%89%88-2bb5a0?style=flat-square&logo=github" alt="下载中文版"></a>
<a href="https://github.com/sys0507/fde-workflow/releases/latest/download/fde-workflow-en.zip"><img src="https://img.shields.io/badge/Download-English%20edition-0f1b3d?style=flat-square&logo=github" alt="Download the English edition"></a>
<a href="https://github.com/sys0507/fde-workflow/actions/workflows/checks.yml"><img src="https://github.com/sys0507/fde-workflow/actions/workflows/checks.yml/badge.svg" alt="Checks"></a>
<a href="LICENSE"><img src="https://img.shields.io/badge/license-all%20rights%20reserved-555555?style=flat-square" alt="许可：保留所有权利"></a>

</div>

---

FDE 指驻场到客户业务里、把 AI 项目做到能用的工程师。FDE Workflow 给编程 Agent 一套适合这个角色的工作方法：从客户的一句需求，到需求对齐、开发、验证、交付和后续修改。这些 skill 不含任何客户信息、品牌或 Logo，可以用在任何项目上。

**公开可见，保留所有权利，不授予开源许可。** 第三方组件保留各自的许可证。详见 [LICENSE](LICENSE) 和 [NOTICE.md](NOTICE.md)。

## 选择版本

本仓库包含同一套工作流的两个完整版本。每个版本都能单独安装、运行和测试，互不依赖。

| | English | 简体中文 |
|---|---|---|
| 目录 | [`en/`](en/) | [`zh-CN/`](zh-CN/) |
| 完整说明 | [en/README.md](en/README.md) | [zh-CN/README.md](zh-CN/README.md) |
| 下载 | [fde-workflow-en.zip](https://github.com/sys0507/fde-workflow/releases/latest/download/fde-workflow-en.zip) | [fde-workflow-zh-CN.zip](https://github.com/sys0507/fde-workflow/releases/latest/download/fde-workflow-zh-CN.zip) |
| skill 和 Agent 写出的文档（PRD、规格、验证记录）用的语言 | 英文 | 中文 |

一个工作区只装一个版本。两个版本的 skill 名字相同，在已装好一个版本的工作区里再装另一个，安装脚本会停下来。

Agent 实战试用是在中文版上做的。英文版是翻译版：脚本、模板、校验器和测试都同步改过，自动测试全部通过，但试用用例没有用英文重跑。

## 它做什么

| 问题 | 做法 |
|---|---|
| 客户到底在做什么？ | 整理资料、逐个追问，分清“客户说的”和“我们猜的” |
| 我们承诺系统怎么工作？ | 写成需求和规格，每条都有编号和依据 |
| 哪个功能兑现这个承诺？ | 拆成功能和任务，从需求到代码能一路查到 |
| 怎么证明做到了？ | 真的运行检查，由脚本留下记录 |

```mermaid
flowchart LR
    Z[Step 0<br/>安装与选起点] --> A[Step 1<br/>弄清问题]
    A --> B[Step 2<br/>写开发依据]
    B --> C[Step 3<br/>逐个功能开发与验证]
    C --> D[Step 4<br/>交付]
    D --> E[客户反馈]
    E -->|按影响范围回到对应步骤| B
    E -->|只影响一个功能| C
    C -->|下一个已授权的功能| C
```

只有新项目才走完整流程。修一个问题不需要重做需求、看板或原型。27 个 skill 按步骤分组列在[中文版说明](zh-CN/README.md#27-个-skill)里。

## 快速开始

**1. 准备**：Python 3.10 以上，以及 Codex 或 Claude Code。下面的命令写作 `python3`，Windows 上换成 `py -3` 或 `python`。

**2. 获取本包**：下载上面任一个压缩包并解压，或者克隆仓库：

```bash
git clone https://github.com/sys0507/fde-workflow.git
```

**3. 建一个工作区目录**，把客户资料放进里面的 `Raw/`。已有项目时，用项目所在的上一层目录作为工作区。

**4. 把要用的版本安装到工作区**：

```bash
python3 fde-workflow/zh-CN/scripts/install_skills.py <工作区路径>    # 从克隆的仓库安装
python3 fde-workflow-zh-CN/scripts/install_skills.py <工作区路径>    # 从解压的压缩包安装
```

安装脚本只把 skill 和它们用到的资料复制或链接到 `.agents/`（Codex）和 `.claude/`（Claude Code），并在工作区的 `AGENTS.md` 里写入一段路由说明。`.git` 和仓库根目录的文件不会被装进去。`--platform`、`--check`、`--update` 等选项见[安装说明](zh-CN/README.md#安装说明)。

**5. 在工作区里启动 Codex 或 Claude Code**，用自己的话说明情况：

> 我有一份客户访谈纪要，从哪里开始？

不知道该用哪个 skill 时，用总入口：Codex 写 `$fde-workflow`，Claude Code 写 `/fde-workflow`。

## 仓库结构

```text
fde-workflow/
├── README.md              英文首页
├── README.zh-CN.md        中文首页（本页）
├── en/                    英文版：skills/、vendor/、scripts/、README.md
├── zh-CN/                 中文版，结构相同
├── docs/assets/           封面图
├── scripts/               仓库检查和发布打包
├── .github/workflows/     CI 和发布
├── LICENSE · NOTICE.md · SECURITY.md · CONTRIBUTING.md
└── CHANGELOG.md · VERSION
```

## 测试

每个版本有自己的测试脚本：

```bash
python3 en/scripts/run_tests.py
python3 zh-CN/scripts/run_tests.py
```

CI 会在 Ubuntu 和 Windows 上分别测试两个版本，在空工作区里试装一次，并打出发布用的压缩包。自动测试只能说明脚本、模板和校验器能用；Agent 在真实任务里是否照规则做，见[实测情况](zh-CN/README.md#实测情况与已知限制)。

## 相关项目

[fde-research](https://github.com/sys0507/fde-research) 覆盖实施之前的阶段：调研、业务方案、技术设计和交付估算。进入实施后，由 FDE Workflow 接手。

## 权利与许可

本仓库的原创内容公开可见，保留所有权利，见 [LICENSE](LICENSE)。两个版本里收录的第三方 skill 和方法资料保留各自的许可证，清单见 [NOTICE.md](NOTICE.md)。再分发或商用前请阅读对应许可证，尤其是 MinerU 有附加条款。
