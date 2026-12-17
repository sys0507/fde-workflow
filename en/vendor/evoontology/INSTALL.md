# Connecting EvoOntology (evo-semantic MCP)

The skills `build-ontology`, `explore-ontology` and `evolve-ontology` work through the `evo-semantic` MCP tools. This folder is the local runtime of that MCP service. It needs only the Python 3 standard library, no `pip install` and no network.

| Content | Location |
|---|---|
| MCP service | `evoontology/runtime/mcp_server.py` |
| Launcher | `scripts/launch_evo_semantic_mcp` (macOS/Linux), `scripts/launch_evo_semantic_mcp.cmd` (Windows) |
| Changed here | `evoontology/visualization/template.html`: the bilingual page was reduced to English |
| License | `LICENSE` (MIT); each of the three skills keeps its `UPSTREAM-LICENSE` |
| Upstream | `plugins/evoontology-codex/` of `ruc-datalab/EvoOntology` at commit `f64413dae88d88645b1f2c069cf4e17308ad0f89` |

The launcher forces UTF-8 and looks for Python in this order: environment variable `EVO_ONTOLOGY_PYTHON` -> the runtime that comes with Codex -> `python3` / `py -3` / `python`. The ontology workspace (`.evoontology/`) is inside the product project, separate from this runtime.

## Location

The installer in the package root puts this folder together with the skills into `.agents/vendor/evoontology/` (Codex) or `.claude/vendor/evoontology/` (Claude Code) of the workspace. `<VENDOR>` below is the absolute path of the actual location. On macOS/Linux make sure the launcher is executable before the first use: `chmod +x <VENDOR>/scripts/launch_evo_semantic_mcp`.

## Codex

Register it in `~/.codex/config.toml` (newer versions also support `.codex/config.toml` in trusted projects; see the official documentation of your version):

```toml
[mcp_servers.evo-semantic]
command = "<VENDOR>/scripts/launch_evo_semantic_mcp"

# Windows:
# command = "cmd"
# args = ["/c", "<VENDOR>\\scripts\\launch_evo_semantic_mcp.cmd"]
```

Or use the command `codex mcp add evo-semantic -- <VENDOR>/scripts/launch_evo_semantic_mcp`.

## Claude Code

Register it in `.mcp.json` in the workspace root (project level, can be shared with the workspace):

```json
{
  "mcpServers": {
    "evo-semantic": {
      "command": "<VENDOR>/scripts/launch_evo_semantic_mcp",
      "args": []
    }
  }
}
```

On Windows write `"command": "cmd", "args": ["/c", "<VENDOR>\\scripts\\launch_evo_semantic_mcp.cmd"]`. Or use the command `claude mcp add --scope project evo-semantic -- <VENDOR>/scripts/launch_evo_semantic_mcp`. Claude Code asks the user to trust a project-level MCP when it is loaded for the first time.

## Check the Connection

- Open a new session and check that the `evo-semantic` tools are listed (such as `visualize_ontology` and `publish_ontology_build`). A configuration file without these tools in the session is not a connection.
- To investigate startup problems set `EVO_ONTOLOGY_DEBUG=1`; the log is `evo-semantic-launch.log` in the system's temporary folder.
- On 2026-11-30, `initialize` and `tools/list` were completed over stdio on Windows through `launch_evo_semantic_mcp.cmd` and returned 29 tools. Building an ontology end to end in a Codex or Claude Code session has not been verified.

## Showing Results

`presentation:"codex"` keeps its upstream name; it only starts a preview service on the local loopback and returns a `browser_url` that any host with a browser tool can open. Without a browser tool use `presentation:"external"` to open the system browser, or give the `html_path`. See the Presentation sections in the three skills.
