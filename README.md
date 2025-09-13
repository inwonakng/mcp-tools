# MCP Tools

MCP server that provides tools to delegate complex tasks to Gemini CLI from Claude Code.

## Features

- **delegate_to_gemini**: Send any task and content to Gemini for processing
- **parse_document_with_gemini**: Extract information from large documents
- **analyze_code_with_gemini**: Perform code analysis and reviews
- **summarize_with_gemini**: Create summaries of large content

## Prerequisites

[Install Gemini CLI](https://github.com/google-gemini/gemini-cli)

## Installation

1. Clone this repository
2. Install dependencies:

   **Using Pixi:**

   ```bash
   pixi install
   ```

   **Using UV:**

   ```bash
   uv sync
   ```

## Claude Code Integration

Add to your Claude Code configuration:

**Using Pixi:**

```bash
claude mcp add mcp-tools --scope user --transport stdio -- sh -c "cd /path/to/mcp-tools && pixi run mcp-server"
```

**Using UV:**

```bash
claude mcp add mcp-tools --scope user --transport stdio -- sh -c "cd /path/to/mcp-tools && uv run python -m mcp_tools"
```

Or manually add to `claude_desktop_config.json`:

**Using Pixi:**

```json
{
  "mcpServers": {
    "mcp-tools": {
      "type": "stdio",
      "command": "sh",
      "args": ["-c", "cd /path/to/mcp-tools && pixi run mcp-server"]
    }
  }
}
```

**Using UV:**

```json
{
  "mcpServers": {
    "mcp-tools": {
      "type": "stdio",
      "command": "sh",
      "args": ["-c", "cd /path/to/mcp-tools && uv run python -m mcp_tools"]
    }
  }
}
```

Replace `/path/to/mcp-tools` with the actual path to this project.
