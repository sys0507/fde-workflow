# Commands and Options

The complete description of "How to Read" in `SKILL.md`.

Use `scripts/session_history.py` of this skill; it needs only the Python 3 standard library, plus `codex` in PATH for Codex sessions. Replace `<skill-dir>` with the `read-session-context` folder (where `SKILL.md` is) and `THREAD`, `TURN`, `ITEM` with actual IDs. (A Claude Code session ID is the session file name; a turn ID is the uuid of the user message of that turn.) On Windows replace `python3` with `py -3` or `python`.

## Platform and Listing Candidates

`--platform auto|codex|claude` goes before the subcommand. The default `auto` reads Claude Code sessions inside Claude Code and Codex sessions inside Codex. State it for lookups across platforms, for example `session_history.py --platform codex list` in Claude Code. Both sources give the same JSONL structure. Tool calls of Claude Code map to `dynamicToolCall` (tool name, arguments, output, `failed`/`completed`); thinking, injected meta messages and sub-agent sidechains are not exported.

```bash
python3 <skill-dir>/scripts/session_history.py list --cwd /absolute/project/path
python3 <skill-dir>/scripts/session_history.py list --title 'part of the title'
python3 <skill-dir>/scripts/session_history.py list --since '2026-09-28T00:00:00+00:00'
```

`--title` filters titles only and `--since` filters by last update of the session; neither searches text or message dates. `next_cursor` means there are more candidates; continue with `--cursor`. Add `--archived` when the user names an archived session (Codex only; Claude Code has no archive list); it lists archived records without restoring them. Use `--all-projects` only for an explicit lookup across projects. `"is_current": true` marks the session in progress; exclude it.

## Locating and Looking Up

Look at recent turns first:

```bash
python3 <skill-dir>/scripts/session_history.py read THREAD --limit 6
python3 <skill-dir>/scripts/session_history.py search THREAD --query 'permission' --query 'role'
python3 <skill-dir>/scripts/session_history.py show THREAD --turn TURN
python3 <skill-dir>/scripts/session_history.py show THREAD --turn TURN --item ITEM
```

`search` is a literal search in one session with OR between keywords. It searches user and assistant text; add `--actions` for execution evidence. Fragments only locate. `complete_scan: false` means it stopped at the hit limit, so you cannot conclude that nothing else exists; narrow the keyword or raise `--max-hits`. Attachments are references only; do not claim to understand one you did not read.

`show` looks up original text or tool evidence by `turnId/itemId`. Its `text` is JSON-serialized; restore escapes when quoting. Continue with `--offset` when there is a `next_offset`; a displayed fragment is not the whole message. Internal reasoning, text injected by hooks and unrecognized internal items are not exported.

## Complete and Incremental Reading

Write complete or incremental reads to a temporary file so that output limits do not swallow turns. The temporary folder is in `.fde/session-history/` inside the workspace (many environments only allow writing there). Do not write outside the workspace, and do not work around a refusal. Run only the read command you need:

```bash
mkdir -p .fde/session-history && history_run_dir=$(mktemp -d .fde/session-history/run.XXXXXX)
python3 <skill-dir>/scripts/session_history.py read THREAD --all --out "$history_run_dir/history.jsonl"
python3 <skill-dir>/scripts/session_history.py read THREAD --after-turn LAST_READ_TURN --out "$history_run_dir/update.jsonl"
rm -rf "$history_run_dir"; rmdir .fde/session-history .fde 2>/dev/null   # clean up; rmdir only removes empty folders
```

```powershell
# Windows PowerShell (py -3 can be replaced with python)
New-Item -ItemType Directory -Force .fde/session-history | Out-Null
$run = Join-Path .fde/session-history ("run." + [guid]::NewGuid().ToString("N").Substring(0, 6))
New-Item -ItemType Directory $run | Out-Null
py -3 <skill-dir>/scripts/session_history.py read THREAD --all --out "$run/history.jsonl"
# clean up: delete this run first, then session-history and .fde if they became empty
Remove-Item -Recurse -Force $run
foreach ($d in ".fde/session-history", ".fde") { if ((Test-Path $d) -and -not (Get-ChildItem $d -Force)) { Remove-Item $d } }
```

In a git repository make sure `.fde/` is in `.gitignore`; without git skip this. The original session is the source. The temporary file is a copy that can be rebuilt, exists only for this reading, does not go into the repository and is no global chat archive. After organizing and checking, clean up the folder you created and parent folders that became empty. Keep derived files only when the user wants a handover file, with source and coverage.

## Output Format and Coverage

Every JSONL line is a `session`, `turn` or `coverage` record. Turns come **newest first**; items inside a turn keep their order. Read temporary files in chunks by complete records and items, not just head and tail; when a line is too long, parse it with Python and show the whole message in parts. Only content you really read may enter a conclusion. Read the agreed range for a complete takeover; a topic lookup may select parts but states what was not read.

Check the final `coverage` and the exit code:

- Only `read.complete_history: true` means the file goes from the latest turn back to the beginning. Results that start from an older page are not marked complete.
- `scope_complete: false`, an error, truncated output or an unread export file must not be called "the whole context". Keep `next_cursor` and continue.
- `checkpoint` has the source session and the last turn ID of the first page read. Keep it in the takeover result of this window; each window keeps its own progress. Reading older pages does not replace the latest checkpoint.
- An increment **includes the previous last turn** to complete output that was still in progress. Compare with the earlier content and do not count overlapping items as new work. When the anchor is missing, say so and choose the range again.
- A session that is still working is no atomic snapshot. State the time of reading and what was in progress, and read incrementally when the latest progress is needed.
