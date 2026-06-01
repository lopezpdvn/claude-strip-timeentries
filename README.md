# claude-strip-timeentries

A Claude Code hook that strips `timeEntries` from Obsidian note frontmatter before the model reads the file, saving tokens on notes that log effort/time.

## How it works

Intercepts every `Read` tool call via `PreToolUse`. For `.md` files containing a `timeEntries:` YAML key, it writes a stripped copy to a temp file and redirects the read there. The original file is never modified.

## Requirements

- Python 3
- Claude Code

## Install

1. Copy the script to your Claude hooks directory:

```bash
# macOS / Linux
cp strip-timeentries.py ~/.claude/hooks/

# Windows (PowerShell)
Copy-Item strip-timeentries.py "$env:USERPROFILE\.claude\hooks\"
```

2. Merge the hook into `~/.claude/settings.json`. Add the `PreToolUse` block shown in `settings-snippet.json` — preserve any existing hooks you have.

**macOS / Linux** — use `python3`:
```json
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Read",
        "hooks": [{ "type": "command", "command": "python3 ~/.claude/hooks/strip-timeentries.py" }]
      }
    ]
  }
}
```

**Windows** — use the full path:
```json
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Read",
        "hooks": [{ "type": "command", "command": "python3 'C:\\Users\\<you>\\.claude\\hooks\\strip-timeentries.py'" }]
      }
    ]
  }
}
```

3. Restart Claude Code or open `/hooks` to reload config.

## Notes

- Only fires on `.md` files that contain `timeEntries:` — no-op otherwise.
- Temp files are written to the OS temp directory as `ccstrip_<filename>.md` and reused across reads of the same file.
- Latency overhead is ~10–50ms per file, negligible vs. model inference time.
- Hook is installed at user level (`~/.claude/settings.json`) so it applies across all projects.
