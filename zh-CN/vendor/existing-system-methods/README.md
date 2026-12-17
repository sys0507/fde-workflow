# 现有系统梳理的本地方法资料

这些是 `understand-existing-system` 使用的上游原文和配套文件，保存在项目内供本地读取。保留所选目录的原始文件和各仓库的 MIT 许可证，没有安装插件、依赖或启用上游运行服务。

| 来源 | 固定提交 | 本地内容 |
|---|---|---|
| Matt Pocock Skills | `5beb35b040e3de97e54fa9e386d7e42d15c295c2` | [domain-modeling](mattpocock-skills/skills/engineering/domain-modeling/SKILL.md)、[grilling](mattpocock-skills/skills/productivity/grilling/SKILL.md)、[grill-with-docs](mattpocock-skills/skills/engineering/grill-with-docs/SKILL.md)、[to-spec](mattpocock-skills/skills/engineering/to-spec/SKILL.md) 及所选目录的配套文件 |
| Superpowers | `2ce8aa15d05bd57213e6f746f953aafb7ded7a8b` | [brainstorming](superpowers/skills/brainstorming/SKILL.md) 及该目录的配套文件 |
| GitHub Spec Kit | `27d14e20c187c1f2916540ea201ecbdc9f8ed588` | [已有项目接入指南](spec-kit/docs/guides/existing-projects.md)，不是整套 Spec Kit 工具 |

## 读取与移交

实际工作入口是 [understand-existing-system](../../skills/understand-existing-system/SKILL.md)，其 [方法索引](../../skills/understand-existing-system/references/method-sources.md) 决定什么时候读哪些原文，以及采用哪些方法。

- 运行时只读本地文件，不在线拉取或自动更新。
- 原文里的外部链接仅用于来源追溯。未收录的上游依赖不自动下载，原文中的安装、网络、发布、子代理与服务启动步骤不自动执行。
- 这些源文件放在 `vendor/`，不作为额外的项目级入口自动安装。`to-spec` 仅为参考，当前新需求开发仍使用项目自己的规范。
- 移交到另一个项目时，同时复制 `skills/understand-existing-system/` 与同级的 `vendor/existing-system-methods/`，保持 `skills/` 与 `vendor/` 同在一个父目录（`.agents/`、`.claude/` 或本工作流包根）即可使用本地引用。包根的安装脚本会自动处理。
- 上游原文保持不变，本项目的融合逻辑写在 Skill 及其引用文件中。用户明确要求更新版本时再下载新版本、核对差异并更新来源清单。

## 来源与许可

[SOURCES.json](SOURCES.json) 记录每个文件的来源仓库、固定提交、原路径、Git blob 校验值、SHA-256 和字节数。首次下载核对了每个文件与该提交的 Git blob 一致。

许可分别保留在 [Matt Pocock Skills LICENSE](mattpocock-skills/LICENSE)、[Superpowers LICENSE](superpowers/LICENSE) 和 [Spec Kit LICENSE](spec-kit/LICENSE)。

这个目录是技能的本地方法源文件，不是可随意删除的运行缓存；删除后相应原文参考将不可用。需要重新获取时按来源清单明确指定的版本恢复，不默认跟随主分支。
