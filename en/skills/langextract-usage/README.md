# langextract-usage: extract structured information from text

> This page is for people. It was written for this workflow package and is not upstream content. The Agent follows [SKILL.md](SKILL.md), which keeps the upstream text; the upstream README is [UPSTREAM-README.md](UPSTREAM-README.md).

Uses Google's open-source library LangExtract to let a large model extract the kinds of information you define from text, such as people, events, quantities and relations. Each item can be traced to its position in the original text.

## When to use it

| Situation | Use |
|---|---|
| You have text and need a few fixed kinds of information with their source | this skill |
| You still have PDFs or scans | convert them to text with `docling` or `mineru` first |
| The overall solution is not settled | `prepare-business-data` |
| The fields already exist in a table | query the table; no model needed |

## Before you start

- Install: `pip install langextract`; for OpenAI models `pip install langextract[openai]`.
- Choose a model: Gemini (default) and OpenAI run in the cloud, need a key, send your text out and cost money. Ollama runs locally and needs no key.
- Set the key as an environment variable yourself; never paste it into the conversation.
- Prepare one or two examples **close to your business**; they affect the result most.

## How to call it

Codex: `$langextract-usage`. Claude Code: `/langextract-usage`. For example:

- "Extract roles, actions and problems from these interviews, traceable to the sentence. Use a local model."

## Example Prompts

Copy a prompt, replace the parts in `<angle brackets>` and send it to Codex or Claude Code.

**Extract information from text**

```text
Use `langextract-usage` to extract <kinds of information> from <location of text>.
Every item must be traceable to its position in the original.
Show me one or two examples close to the business first, then try a small amount of text.
Use <a local model / an approved cloud model> and do not switch to another service.
List results without a position separately; they do not count as proven.
```

**Check the extraction**

```text
Use `langextract-usage` to check which items in <location of results> have no position in the original
and which may have been reworded or made up by the model.
Explain the reasons and suggest better examples or parameters. Do not call the model again yet.
```

## Writing good examples

1. The extracted content in an example must be copied verbatim, not paraphrased.
2. List items in the order they appear in the text.
3. Use one class name for one kind of information.
4. The example shows exactly the attributes you want.

`examples/` has three runnable scripts: basic extraction, several documents and relations.

## Common parameters

| Parameter | Effect |
|---|---|
| `extraction_passes` | number of passes; more finds more but is slower and more expensive, start with 1 |
| `max_char_buffer` | length of each piece of text |
| `max_workers` | parallel calls; the effect depends on the model |
| `context_window_chars` | adds the previous text so that "it" or "the company" can be understood |

## What you get

A JSONL file with class, original text, attributes and position of each item, and optionally a web page that shows them.

## Notes

- An item without a position (`char_interval` is empty) was not found in the text and may be reworded or made up. List it separately and do not treat it as proven.
- A position only shows that the text contains the passage, not that the relation is right. People confirm business conclusions.

## How it connects to other skills

Called after `prepare-business-data` has chosen it; candidates can be used as input for `build-ontology`.

## Source, license and trial results

- Upstream: google/langextract, Apache-2.0 license, see `UPSTREAM-LICENSE`. The fixed version is recorded in `prepare-business-data/references/upstream-skills.json`.
- No real extraction has been run in this workflow yet.

## Folder contents

| File | Content |
|---|---|
| `references/providers.md` | configuration of the model services |
| `references/prompt-validation.md` | finding mistakes in examples early |
| `references/resolver-params.md` | tuning the positions in the text |
| `examples/` | three example scripts |
