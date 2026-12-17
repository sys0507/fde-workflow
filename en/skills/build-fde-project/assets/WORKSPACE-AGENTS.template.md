# AGENTS.md (workspace entry)

This directory is the project workspace, not the product source code. Codex reads this file directly; Claude Code imports it through `@AGENTS.md` in the `CLAUDE.md` next to it.

## Folders

- `Raw/`: customer originals, read-only. Keep file names and content; never write derived documents here.
- `{{PROJECT_DIR_NAME}}/`: the product project ({{PRODUCT_NAME}}). Rules, documents and source code of the product are all inside.
- `.agents/skills/`, `.claude/skills/`: the skills of this workflow (installed per platform).

## How to Work

- Before working on product requirements, specs, development, acceptance or delivery, read `{{PROJECT_DIR_NAME}}/AGENTS.md` and follow its material entry points and development rules.
- Write derived documents to `{{PROJECT_DIR_NAME}}/docs/`; never modify the originals in `Raw/`.

{{ROUTING_RULES}}
