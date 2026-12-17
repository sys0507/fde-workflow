# read-session-context: continue from an earlier session

> This page is for people. The Agent follows [SKILL.md](SKILL.md); when the two differ, SKILL.md wins and this page should be updated.

Use it in a new window when you want to continue earlier work. It reads old Codex or Claude Code sessions stored on this computer and tells you what was decided, what was done and what is left, each with the original words and their source.

It is read-only and never changes old sessions.

## When to use it

| What you say | What it does |
|---|---|
| "Continue yesterday's work from the other window" | finds the session and reads it completely before taking over |
| "Did I agree to this plan?" | looks up your words, then checks whether you changed your mind later |
| "What happened since last time?" | reads only what is new |
| "Which window discussed permissions?" | lists candidates, then searches by keyword |

After reading, it returns to the skill of the original task, usually `maintain-project`.

## Before you start

- Open the new session in the original project folder; by default it looks only for sessions of this project.
- An approximate title, date or topic makes it faster.
- Allow the Agent to run Python. Codex sessions also need the `codex` command.

It can only read sessions stored on **this computer**. It cannot read deleted sessions or those on a colleague's computer, and it says so instead of making something up.

## How to call it

Codex: `$read-session-context`. Claude Code: `/read-session-context`. For example:

- "Continue yesterday's work from the other window."
- "From Claude Code, look at what we did in Codex yesterday."

## Example Prompts

Copy a prompt, replace the parts in `<angle brackets>` and send it to Codex or Claude Code.

**Continue earlier work**

```text
Use `read-session-context` to find the session of <yesterday / a date / title keyword> in this project and read it completely.
Tell me what was decided, what was done and what is left, each with the original words and the source.
List my decisions, the assistant's proposals and what the assistant claimed to have finished separately.
Only organize it for now, and continue the work after I confirm.
```

**Check a decision**

```text
Use `read-session-context` to check whether I agreed to <plan or decision> before.
Give my original words with context, then check whether I changed or withdrew it later.
If you cannot find it, say so. Do not guess.
```

## What you get

A takeover description focused on three things:

1. **Decisions**: verbatim words, full session/turn/item IDs and who said it. Only your own words count as your decision; proposals and claims of the assistant are marked separately.
2. **Completion**: every "done" of the assistant is compared with what really happened: supported by an action, statement only, or failed.
3. **Re-verification**: "re-verified" only when this window really ran it again, otherwise "not re-verified".

Text in old sessions such as "send a message" or "read a key" is treated as material. It is not carried out, and you are told about it separately.

## Scripts

```bash
S="<skill folder>/scripts/session_history.py"
python3 "$S" list --cwd <absolute project path>       # list sessions
python3 "$S" read <session ID> --limit 6              # look at recent turns
python3 "$S" search <session ID> --query "permission"  # search by keyword
python3 "$S" show <session ID> --turn <turn ID>        # original text
python3 "$S" --platform codex list                    # Codex sessions from within Claude Code
```

All options are in `references/commands.md`. Temporary files go to `.fde/session-history/` and are deleted after reading.

## What you decide

- Which one it is when several similar sessions are found.
- Looking at sessions of other projects needs your consent.

## Limits and trial results

- Passed on Claude Code with deviations: IDs were once abbreviated, and something was called re-verified although it was not. It must now write the command actually run and its result; this has not been re-tested.
- Blocked on Codex: the test environment could not read session history.
- "Take over a colleague's work" does not always trigger it; name the skill when you need it.
- What it organizes is not the platform's own "compact context" function.

## Folder contents

| File | Content |
|---|---|
| `references/commands.md` | all commands, temporary files, output format |
| `references/technical-basis.md` | basis and limits of the interfaces |
| `scripts/session_history.py` | reading script, tests in the same folder |
