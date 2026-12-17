# prepare-requirement-materials：放客户原件的目录

> 这份说明给人看。Agent 执行时以 [SKILL.md](SKILL.md) 为准；两者不一致时，以 SKILL.md 为准并更新本文件。

在 `Raw/confirmed-requirements/` 下建三个目录，并告诉你每个目录该放什么。它只建目录，不读内容、不改原文、不整理需求。

## 什么时候用

| 情况 | 用什么 |
|---|---|
| 准备开始收集已确认的需求资料，想有个统一的放法 | 用本 skill |
| 资料已经在手，要整理成可引用的依据 | `normalize-project-requirements` |
| 资料很少、业务还说不清 | `understand-business` |

这一步可以跳过：资料已经放好时，直接进入整理。

## 开始前准备

只需要知道工作区在哪里，也就是放 `Raw/` 的那一层。

## 怎样调用

Codex 写 `$prepare-requirement-materials`，Claude Code 写 `/prepare-requirement-materials`。可以这样说：

- “先把放客户资料的目录建好，告诉我每个目录放什么。”

## 自然语言提示词

复制后直接发给 Codex 或 Claude Code，把 `<尖括号>` 里的内容换成自己的。

**准备目录**

```text
使用 `prepare-requirement-materials`，在当前工作目录的 Raw/ 下准备
confirmed-requirements/，包含 customer-requirements/、
communication-records/、business-agreements/ 三个子目录。
告诉我每类应放哪些文件。先只准备目录，保留已有内容。
```

**顺便把已有资料放进去**

```text
使用 `prepare-requirement-materials`，先准备好三个需求资料目录，
再把 <来源文件夹> 里的需求资料复制到对应目录，保留原件和原文件名。
同名的、分不清该放哪类的，先列出来问我，不要覆盖或猜测。
```

## 会得到什么

```text
Raw/confirmed-requirements/
├── customer-requirements/     需求说明、业务目标、范围、验收约定
├── communication-records/     已核对的会议纪要、访谈、补充沟通
└── business-agreements/       业务口径、处理规则、责任边界、限制条件
```

## 放资料时注意

- 保留原文件名、内容、日期和已有的确认说明。
- 放进“已确认”目录，不会让内容自动变成已确认。文件里写着“待确认”的，仍然是待确认。
- 一份文件涉及多个方面时，只放一处，不复制三份。
- 想让 Agent 代为复制时，要说清来源。同名冲突或归属不明的文件，它会先列出来，不覆盖、不猜。

## 和其他 skill 的衔接

- 上一步：`build-fde-project`（新项目）。
- 下一步：资料放好后用 `normalize-project-requirements`。

## 限制与实测情况

- 没有脚本，由 Agent 直接建目录。
- 还没有单独的试用记录。

## 目录内容

只有 `SKILL.md` 和 Codex 用的界面信息 `agents/openai.yaml`。
