"""MCP Tools - Custom toolkit for delegating tasks to Gemini CLI"""

from .server import mcp, delegate_to_gemini, parse_document_with_gemini, analyze_code_with_gemini, summarize_with_gemini

__version__ = "0.1.0"
__all__ = [
    "mcp",
    "delegate_to_gemini",
    "parse_document_with_gemini",
    "analyze_code_with_gemini",
    "summarize_with_gemini"
]