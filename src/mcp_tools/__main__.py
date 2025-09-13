#!/usr/bin/env python3
"""Entry point for running MCP server"""

from .server import mcp

if __name__ == "__main__":
    mcp.run()