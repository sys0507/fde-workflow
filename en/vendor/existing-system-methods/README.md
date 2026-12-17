# Local Method Material for Mapping Existing Systems

These upstream originals and their files are used by `understand-existing-system` and stored in the project for local reading. The original files of the selected folders and the MIT licenses of the repositories are kept. No plug-ins, dependencies or upstream services are installed or enabled.

| Source | Fixed commit | Local content |
|---|---|---|
| Matt Pocock Skills | `5beb35b040e3de97e54fa9e386d7e42d15c295c2` | [domain-modeling](mattpocock-skills/skills/engineering/domain-modeling/SKILL.md), [grilling](mattpocock-skills/skills/productivity/grilling/SKILL.md), [grill-with-docs](mattpocock-skills/skills/engineering/grill-with-docs/SKILL.md), [to-spec](mattpocock-skills/skills/engineering/to-spec/SKILL.md) and files of the selected folders |
| Superpowers | `2ce8aa15d05bd57213e6f746f953aafb7ded7a8b` | [brainstorming](superpowers/skills/brainstorming/SKILL.md) and files of that folder |
| GitHub Spec Kit | `27d14e20c187c1f2916540ea201ecbdc9f8ed588` | [guide for existing projects](spec-kit/docs/guides/existing-projects.md), not the whole Spec Kit |

## Reading and Handover

The actual entry is [understand-existing-system](../../skills/understand-existing-system/SKILL.md). Its [method index](../../skills/understand-existing-system/references/method-sources.md) decides when to read which original and which methods are adopted.

- Only local files are read at run time; nothing is fetched or updated online.
- External links in the originals are only for tracing sources. Upstream dependencies that are not included are not downloaded, and steps for installation, network, publishing, sub-agents or starting services are not executed automatically.
- These files are in `vendor/` and are not installed as extra project entries. `to-spec` is only a reference; new requirements follow the project's own rules.
- When moving to another project, copy `skills/understand-existing-system/` and the sibling `vendor/existing-system-methods/` together and keep `skills/` and `vendor/` in one parent folder (`.agents/`, `.claude/` or the package root), so local references work. The installer in the package root does this.
- The upstream originals stay unchanged; the adaptation for this project is in the skill and its references. Download a new version, compare and update the source list only when the user explicitly asks.

## Sources and Licenses

[SOURCES.json](SOURCES.json) records repository, fixed commit, original path, Git blob checksum, SHA-256 and size of each file. On download every file was checked against the Git blob of its commit.

The licenses are kept in [Matt Pocock Skills LICENSE](mattpocock-skills/LICENSE), [Superpowers LICENSE](superpowers/LICENSE) and [Spec Kit LICENSE](spec-kit/LICENSE).

This folder is a local source of methods for the skill and no cache that can be deleted at will; without it the originals are unavailable. To restore it, use the versions in the source list instead of following a main branch.
