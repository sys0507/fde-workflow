# Adding the Maintenance Mechanism to an Existing Project

Do this only when the user asks to set up or adjust how this project is maintained. Daily iterations use the main procedure directly and are not configured again each time.

## Determine the Actual Entries First

Read the existing AGENTS, roles of source code and documents, available check commands and existing hooks. Keep current paths and make clear the workspace root and the source entry of each application. Do not modify other project or prototype skills to integrate this procedure.

The project-level location of this skill is `.agents/skills/maintain-project/` (Codex) or `.claude/skills/maintain-project/` (Claude Code). Use an installed copy when there is one; otherwise copy the complete skill as authorized instead of referring to an absolute path on somebody's machine. Project-level integration does not change global configuration.

## Extend AGENTS

Add a short project-specific section "Maintaining this project" (for Claude Code make sure that the `CLAUDE.md` next to it contains the import `@AGENTS.md`; do not copy the text into `CLAUDE.md`) with:

1. The actual entries for source code, current design/specs, verification records and start instructions.
2. New requirements are implemented in the same project with related documents synchronized by impact; confirmed agreements, requests of this round and assumptions under discussion are kept apart.
3. `maintain-project` handles such iterations, and check commands come from the real project.
4. Completion is reported only after new paths, directly affected old paths and document meaning were checked.

Merge minimally when the same agreement exists. With managed markers, update only the content between the one complete pair; when markers are missing, duplicated or out of order, stop writing that part and report the conflict, and never cut text outside the markers. Do not copy the whole skill, round-by-round progress or general rules into AGENTS.

## Connect the Hook

The skill includes the script and an example; the main procedure can call the script directly. Automatic triggering is an additional host integration: the host sends a `Stop` event, the configured command calls `maintenance.py hook`, and the same script checks changes still active in the current session. Connect only platforms that are really used.

Add one `Stop` handler only when a deterministic end check is needed. Replace the absolute path of the example with the actual location on this machine (on Windows replace `python3` with `py -3` or `python`) and regenerate the entry after moving the project. The script needs only the Python standard library.

**Codex**: project `.codex/hooks.json`

```json
{
  "hooks": {
    "Stop": [{"hooks": [{
      "type": "command",
      "command": "python3 /absolute/workspace/.agents/skills/maintain-project/scripts/maintenance.py hook --project /absolute/workspace",
      "timeout": 10,
      "statusMessage": "Checking project maintenance results"
    }]}]
  }
}
```

**Claude Code**: project `.claude/settings.json` (merge with existing settings, do not overwrite other fields)

```json
{
  "hooks": {
    "Stop": [{"hooks": [{
      "type": "command",
      "command": "python3 \"$CLAUDE_PROJECT_DIR/.claude/skills/maintain-project/scripts/maintenance.py\" hook --project \"$CLAUDE_PROJECT_DIR\"",
      "timeout": 10
    }]}]
  }
}
```

Claude Code provides `$CLAUDE_PROJECT_DIR` (the project root where the session started) in the command. `--project` must be the same root that `begin` used; otherwise write the actual absolute path. Quote every path correctly for the shell.

Merge with existing hooks and keep other handlers. Recognize this skill's handler by its full command to avoid registering it twice. Hooks from several sources run together; do not assume that project configuration overrides the others. Verify the check script first, then the event input and session binding.

Native hooks need to be loaded by the host and trusted by the user (after changing settings, Claude Code may require confirmation in `/hooks` or a new session). Installing or writing configuration does not make them active; do not bypass the trust process. Report "file configured", "script verified" and "native event verified / not verified" separately.

## Update and Remove

Update only this skill's section, handler and script; do not rewrite other workflows. After changing protocol or script, verify the affected real samples; do not rerun every project. To remove it, delete only entries that clearly belong to this skill and keep source code, current documents and formal verification records. Clean up the temporary `.fde/maintenance/` (or the older `.codex/maintenance/`) only when no change is active and unique evidence still needed has been moved.
