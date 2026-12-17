# select-agent-architecture：选 Agent 的执行方案

> 这份说明给人看。Agent 执行时以 [SKILL.md](SKILL.md) 为准；两者不一致时，以 SKILL.md 为准并更新本文件。

系统里有多个工具、要等人确认、可能中断再恢复时，用它决定怎么组织执行。它先弄清“谁做什么、状态存在哪、失败怎么办”，再比较普通代码、LangGraph、AgentScope、Pi、DeepSeek Harness、Hermes、Codex、Claude Agent SDK 等。

很多时候，结论是普通代码就够了。

## 什么时候用

| 情况 | 用什么 |
|---|---|
| 任务涉及多个工具、持续状态、人工确认或失败恢复 | 用本 skill |
| 现有 Agent 架构出了问题，想改 | 用本 skill，只改具体缺口 |
| 问题是“怎么查资料” | `select-rag-architecture` |
| 想比较哪个模型更好 | 不在它的范围里 |

## 开始前准备

想清楚这五件事，说不清的它会问：

1. 步骤是固定的，还是要模型临场决定？
2. 动作是只读、可撤销，还是会真的改业务数据？谁批准？
3. 重启之后，哪些状态必须恢复？
4. 真的需要几个独立角色吗？
5. 是给应用加能力、嵌入现成 Agent，还是辅助写代码？

## 怎样调用

Codex 写 `$select-agent-architecture`，Claude Code 写 `/select-agent-architecture`。可以这样说：

- “审核流程要等主管确认，可能隔一天才继续，该怎么设计？”
- “我们打算用 LangGraph，帮我看看合不合适。”

## 自然语言提示词

复制后直接发给 Codex 或 Claude Code，把 `<尖括号>` 里的内容换成自己的。

**只选型**

```text
使用 `select-agent-architecture`，业务流程是 <简述步骤>，
其中 <哪些步骤> 需要人工确认，可能的中断情况是 <等待多久、会不会重启>。
先说明谁做什么、状态存在哪里、失败后怎么恢复，再比较合适的方案。
普通代码能解决就直接说。先不安装任何框架。
```

**检查已有方案**

```text
使用 `select-agent-architecture`，我们打算用 <框架名称> 做 <任务>。
检查它是否适合，重点看暂停恢复、重复执行、权限和人工确认。
不要擅自换框架；有冲突时说明具体问题和最小改动。
```

## 一些基本判断

| 情况 | 先考虑 |
|---|---|
| 步骤短而固定 | 普通代码或任务队列 |
| 要暂停、重启恢复、人工接着做 | LangGraph 一类的状态编排 |
| 确实有独立的分析子任务要汇总 | AgentScope 一类的多角色 |
| 应用要自己控制工具和会话 | Pi、DeepSeek Harness |
| 长期个人助手，跨会话记忆重要 | Hermes |
| 改代码、跑测试，或嵌入编程 Agent | Codex、Claude Code、Claude Agent SDK |

## 它会特别检查什么

- 能从断点恢复，不代表写操作只执行一次。
- 点了“允许使用工具”，不代表业务上批准了。
- 几个 Agent 意见一致，不等于几个人各自复核过。

## 会得到什么

一份选型决定，加上状态、工具权限、人工确认、恢复和取消的具体约定，写进架构文档或 Feature Plan。你要求验证或实现时，再继续做最小版本。

## 需要你决定的事

- 哪些动作必须由人批准。
- 能不能接入新服务、预算多少。

它不会擅自换掉你已经定好的框架或模型。

## 和其他 skill 的衔接

- 上一步：Feature Map 已确认；有检索需求时先用 `select-rag-architecture`。
- 下一步：`feature-spec-planning` 分配任务，`project-evals` 验收。

## 限制与实测情况

- 不提供模型或运行环境。框架版本变化快，采用前要核对官方说明。
- 没有脚本，还没有单独的试用记录。

## 目录内容

| 文件 | 内容 |
|---|---|
| `references/selection.md` | 按业务情况选方案的依据 |
| `references/providers.md` | 各候选的官方能力与版本边界 |
| `references/contracts-and-validation.md` | 状态、工具、恢复的约定与验证 |
| `assets/decision.template.md` | 选型决定模板 |
