# playground: a web page to adjust and look at

> This page is for people. The Agent follows [SKILL.md](SKILL.md); when the two differ, SKILL.md wins and this page should be updated.

Creates a single-file web page: change options on the left, see the effect on the right and copy a prompt back into the conversation at the end. It suits questions that are hard to describe in words and easier to explore.

## When to use it

| Situation | Use |
|---|---|
| Compare designs, explore query conditions, map concepts, review a document point by point | this skill |
| A requirement board of pain points, features and effects | `review-project-requirements`, which has a fixed template |
| A product prototype for the customer to try | `build-frontend-prototype` |

## How to call it

Codex: `$playground`. Claude Code: `/playground`. For example:

- "Make a playground where I can adjust corner radius, shadow and spacing of a card."
- "Turn the call relations of this module into a clickable diagram, I want to comment while I look."

## Example Prompts

Copy a prompt, replace the parts in `<angle brackets>` and send it to Codex or Claude Code.

**Adjust and look**

```text
Use `playground` to make an interactive single-file web page that helps me compare <topic to explore>.
I want to adjust these options: <option one, option two, option three>.
Show the effect of each change immediately, offer a few presets and generate a prompt I can copy.
It must not depend on an external network.
```

**Review a document point by point**

```text
Use `playground` to turn <document path> into a web page I can review point by point.
Let me accept, reject or comment on each suggestion
and collect everything into one text I can copy back. Do not change the original document.
```

## Six general templates

| Template | Used for |
|---|---|
| `design-playground` | components, layout, spacing, color, fonts |
| `data-explorer` | building SQL, API requests, data pipelines, regular expressions |
| `concept-map` | learning and mapping concepts, knowledge gaps, scope |
| `document-critique` | reviewing a document point by point: accept, reject, comment |
| `diff-review` | looking at code changes line by line with comments |
| `code-map` | code structure, component relations, data flow |

With an existing page or template it keeps layout and style and adds only the interaction needed.

## What you get

- One HTML file with styles and scripts inside, without external dependencies.
- New pages are dark by default, have 3-5 presets and react immediately.
- A natural-language prompt with a copy button at the bottom that mentions only the options you changed.

For checking requirements in an FDE project it goes into `docs/02_requirement-playground/`.

## How it connects to other skills

An optional tool, not a required step. The `index.md` of `understand-business` can be used directly as its entry to the material.

## Limits and trial results

- There is no script and no unit test; look at the page in a browser.
- There is no separate trial record yet.

## Folder contents

`templates/` describes the six templates above.
