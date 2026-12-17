# prepare-requirement-materials: folders for customer originals

> This page is for people. The Agent follows [SKILL.md](SKILL.md); when the two differ, SKILL.md wins and this page should be updated.

Creates three folders in `Raw/confirmed-requirements/` and tells you what belongs in each. It only creates folders; it reads and changes no content and organizes no requirements.

## When to use it

| Situation | Use |
|---|---|
| You are about to collect confirmed requirement material and want one place for it | this skill |
| The material is there and must become something you can cite | `normalize-project-requirements` |
| There is little material and the business is unclear | `understand-business` |

You can skip this step when the material is already in place.

## Before you start

You only need to know where the workspace is, that is, the folder containing `Raw/`.

## How to call it

Codex: `$prepare-requirement-materials`. Claude Code: `/prepare-requirement-materials`. For example:

- "Create the folders for customer material first and tell me what goes where."

## Example Prompts

Copy a prompt, replace the parts in `<angle brackets>` and send it to Codex or Claude Code.

**Prepare the folders**

```text
Use `prepare-requirement-materials` to prepare confirmed-requirements/ in Raw/ of the current working directory,
with the sub-folders customer-requirements/,
communication-records/ and business-agreements/.
Tell me which files belong in each. Only prepare the folders for now and keep existing content.
```

**Put existing material there as well**

```text
Use `prepare-requirement-materials` to prepare the three requirement folders first,
then copy the requirement material from <source folder> into the matching folders, keeping originals and file names.
List files with the same name or an unclear category and ask me first. Do not overwrite or guess.
```

## What you get

```text
Raw/confirmed-requirements/
├── customer-requirements/     requirement descriptions, business goals, scope, acceptance agreements
├── communication-records/     checked minutes, interviews, additional communication
└── business-agreements/       business definitions, processing rules, responsibilities, restrictions
```

## When adding material

- Keep file names, content, dates and confirmation notes.
- A file does not become confirmed because it is in the "confirmed" folder. "To be confirmed" inside a file still applies.
- When one file covers several aspects, put it in one place, not three.
- When the Agent should copy files, name the source. It lists name conflicts and unclear files first and neither overwrites nor guesses.

## How it connects to other skills

- Before: `build-fde-project` (new project).
- After: `normalize-project-requirements` once the material is in place.

## Limits and trial results

- There is no script; the Agent creates the folders directly.
- There is no separate trial record yet.

## Folder contents

Only `SKILL.md` and `agents/openai.yaml`, the interface data for Codex.
