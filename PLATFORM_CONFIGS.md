# Cross-Platform Configuration for Sequential Thinking Ultimate

> **Important**: This MCP server requires Python packages installed in a virtual environment. You must either use `uv run` (recommended) or point directly to the venv's Python binary. Using system Python with `VIRTUAL_ENV` environment variables will NOT work.

## Configuration Methods

### Method 1: Using `uv run` (Recommended)

The `uv run` command automatically detects and activates the project's virtual environment. This is the most portable and maintainable approach.

### Method 2: Direct venv Python Path

Alternatively, you can specify the full path to the venv's Python binary. This is faster (~100ms) but requires updating if the venv is recreated.

---

## 1. Claude Code Configuration (WSL/Linux)

Add to project `.mcp.json` or `~/.claude/mcp.json`:

### Option B: Using `uv run` (Recommended)

> **Important**: Use the full path to `uv` because Claude Code may not have `~/.local/bin` in its PATH.

```json
{
  "mcpServers": {
    "sequential-thinking-ultimate": {
      "command": "/home/riche/.local/bin/uv",
      "args": [
        "--directory",
        "/home/riche/MCPs/sequential-thinking-ultimate",
        "run",
        "python",
        "run_server.py"
      ]
    }
  }
}
```

### Option A: Direct venv Python Path
```json
{
  "mcpServers": {
    "sequential-thinking-ultimate": {
      "command": "/home/riche/MCPs/sequential-thinking-ultimate/.venv/bin/python",
      "args": [
        "/home/riche/MCPs/sequential-thinking-ultimate/run_server.py"
      ]
    }
  }
}
```

---

## 2. Claude Desktop Configuration

### macOS
Edit `~/Library/Application Support/Claude/claude_desktop_config.json`:

#### Option B: Using `uv run` (Recommended)
```json
{
  "mcpServers": {
    "sequential-thinking-ultimate": {
      "command": "uv",
      "args": [
        "--directory",
        "/path/to/sequential-thinking-ultimate",
        "run",
        "python",
        "run_server.py"
      ]
    }
  }
}
```

#### Option A: Direct venv Python Path
```json
{
  "mcpServers": {
    "sequential-thinking-ultimate": {
      "command": "/path/to/sequential-thinking-ultimate/.venv/bin/python",
      "args": [
        "/path/to/sequential-thinking-ultimate/run_server.py"
      ]
    }
  }
}
```

### Windows
Edit `%APPDATA%\Claude\claude_desktop_config.json`:

#### Option B: Using `uv run` (Recommended)
```json
{
  "mcpServers": {
    "sequential-thinking-ultimate": {
      "command": "uv",
      "args": [
        "--directory",
        "C:\\path\\to\\sequential-thinking-ultimate",
        "run",
        "python",
        "run_server.py"
      ]
    }
  }
}
```

#### Option A: Direct venv Python Path
```json
{
  "mcpServers": {
    "sequential-thinking-ultimate": {
      "command": "C:\\path\\to\\sequential-thinking-ultimate\\.venv\\Scripts\\python.exe",
      "args": [
        "C:\\path\\to\\sequential-thinking-ultimate\\run_server.py"
      ]
    }
  }
}
```

---

## 3. Cursor Configuration

Edit `~/.cursor/mcp.json`:

### Option B: Using `uv run` (Recommended)
```json
{
  "sequential-thinking-ultimate": {
    "command": "uv",
    "args": [
      "--directory",
      "/home/riche/MCPs/sequential-thinking-ultimate",
      "run",
      "python",
      "run_server.py"
    ]
  }
}
```

### Option A: Direct venv Python Path
```json
{
  "sequential-thinking-ultimate": {
    "command": "/home/riche/MCPs/sequential-thinking-ultimate/.venv/bin/python",
    "args": [
      "/home/riche/MCPs/sequential-thinking-ultimate/run_server.py"
    ]
  }
}
```

---

## Environment Variables (Optional)

These can be added to any configuration above:

```json
{
  "env": {
    "MCP_STORAGE_DIR": "/path/to/storage",
    "DISABLE_THOUGHT_LOGGING": "false",
    "SUMMARY_FREQUENCY": "3"
  }
}
```

| Variable | Description | Default |
|----------|-------------|---------|
| `MCP_STORAGE_DIR` | Directory for persistent thought storage | System temp directory |
| `DISABLE_THOUGHT_LOGGING` | Set to "true" to disable console logging | "false" |
| `SUMMARY_FREQUENCY` | Number of thoughts between summaries | "3" |

---

## Testing the Installation

After updating the configuration:

1. **Claude Code**: Run `/mcp` to reconnect, or restart the session
2. **Claude Desktop**: Restart the application
3. **Cursor**: Restart the editor

Test with a simple sequential thinking prompt:
```
Use sequential thinking to analyze the best approach for building a mobile app in 5 steps.
```

You should see:
- Bullet point summaries every 3 thoughts
- Progress percentage tracking
- Direction indicators for each thought
- Persistent storage across sessions

---

## Troubleshooting

### "ModuleNotFoundError: No module named 'mcp'"

**Cause**: Using system Python instead of the venv Python.

**Solution**: Use one of the methods above (Option A or B). Do NOT use:
```json
{
  "command": "python",  // WRONG - uses system Python
  "command": "/usr/bin/python3",  // WRONG - uses system Python
}
```

### Check uv is installed
```bash
which uv
uv --version
```

### Check Python version (3.10+ required)
```bash
/home/riche/MCPs/sequential-thinking-ultimate/.venv/bin/python --version
```

### Test the server directly
```bash
cd /home/riche/MCPs/sequential-thinking-ultimate
uv run python run_server.py
```

### Verify module installation
```bash
cd /home/riche/MCPs/sequential-thinking-ultimate
uv run python -c "import mcp; print('mcp module found')"
```

### Check MCP logs (Claude Code)
```bash
ls -la ~/.cache/claude-cli-nodejs/*/mcp-logs-sequential-thinking-ultimate/
cat ~/.cache/claude-cli-nodejs/*/mcp-logs-sequential-thinking-ultimate/*.jsonl | tail -20
```

---

## Why Not Use VIRTUAL_ENV Environment Variable?

A common misconception is that setting `VIRTUAL_ENV` and `PYTHONPATH` environment variables will make Python use the venv packages:

```json
{
  "command": "/usr/bin/python3",
  "env": {
    "VIRTUAL_ENV": "/path/to/.venv",
    "PYTHONPATH": "/path/to/project"
  }
}
```

**This does NOT work** because:
- `VIRTUAL_ENV` is just a marker variable for shell scripts - it doesn't change Python's import path
- `PYTHONPATH` adds directories for module lookup, but venv packages are in `.venv/lib/python3.x/site-packages/`, not in the project root
- The only reliable ways to use venv packages are:
  1. Run the venv's Python binary directly (Option A)
  2. Use `uv run` which handles venv activation automatically (Option B)
