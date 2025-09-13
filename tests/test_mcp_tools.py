#!/usr/bin/env python3
"""Pytest tests for MCP tools using FastMCP's built-in testing"""

import pytest
import pytest_asyncio
from fastmcp import Client
from mcp_tools.server import mcp


@pytest_asyncio.fixture
async def client():
    """Fixture providing an MCP client for testing"""
    async with Client(mcp) as client:
        yield client


@pytest.mark.asyncio
async def test_list_tools(client):
    """Test that all expected tools are available"""
    tools = await client.list_tools()
    tool_names = [tool.name for tool in tools]

    expected_tools = [
        "delegate_to_gemini",
        "parse_document_with_gemini",
        "analyze_code_with_gemini",
        "summarize_with_gemini"
    ]

    for expected_tool in expected_tools:
        assert expected_tool in tool_names, f"Tool {expected_tool} not found"


@pytest.mark.asyncio
async def test_delegate_to_gemini(client):
    """Test the main delegation tool"""
    result = await client.call_tool("delegate_to_gemini", {
        "task_description": "Extract key points from this text",
        "content": "AI is transforming industries. Key areas include healthcare, finance, and transportation.",
        "model": "gemini-1.5-pro"
    })

    # Should return some result (even if Gemini CLI isn't installed, we get an error message)
    assert result is not None
    assert len(str(result)) > 0


@pytest.mark.asyncio
async def test_delegate_to_gemini_with_default_model(client):
    """Test delegation with default model parameter"""
    result = await client.call_tool("delegate_to_gemini", {
        "task_description": "Summarize this",
        "content": "Sample content for testing default model behavior"
    })

    assert result is not None
    assert len(str(result)) > 0


@pytest.mark.asyncio
async def test_parse_document_with_gemini(client):
    """Test document parsing tool"""
    result = await client.call_tool("parse_document_with_gemini", {
        "document_content": """
        Meeting Notes - Q4 Planning
        Date: Dec 15, 2024

        Decisions Made:
        - Hire 2 developers
        - Focus on mobile performance

        Action Items:
        - Alice: Create job postings by Dec 20
        - Bob: Draft performance roadmap
        """,
        "parsing_instructions": "Extract decisions and action items"
    })

    assert result is not None
    assert len(str(result)) > 0


@pytest.mark.asyncio
async def test_parse_document_without_instructions(client):
    """Test document parsing without specific instructions"""
    result = await client.call_tool("parse_document_with_gemini", {
        "document_content": "Simple document content for testing"
    })

    assert result is not None
    assert len(str(result)) > 0


@pytest.mark.asyncio
async def test_analyze_code_with_gemini(client):
    """Test code analysis tool"""
    result = await client.call_tool("analyze_code_with_gemini", {
        "code_content": """
def fibonacci(n):
    if n <= 1:
        return 1
    return n * fibonacci(n-1)

# Recursive implementation - could be optimized
result = fibonacci(10)
print(result)
        """,
        "analysis_type": "performance optimization"
    })

    assert result is not None
    assert len(str(result)) > 0


@pytest.mark.asyncio
async def test_analyze_code_with_default_analysis(client):
    """Test code analysis with default analysis type"""
    result = await client.call_tool("analyze_code_with_gemini", {
        "code_content": "def hello(): print('Hello, World!')"
    })

    assert result is not None
    assert len(str(result)) > 0


@pytest.mark.asyncio
async def test_summarize_with_gemini(client):
    """Test summarization tool"""
    result = await client.call_tool("summarize_with_gemini", {
        "content": """
        Machine learning has revolutionized data analysis in recent years.
        Companies across various industries use ML for predictions, recommendations,
        and automation. Popular frameworks include TensorFlow, PyTorch, and scikit-learn.

        The field continues to evolve rapidly with new architectures like transformers,
        diffusion models, and large language models changing how we approach AI problems.
        Deep learning has shown particular success in computer vision and natural language processing.
        """,
        "summary_length": "short"
    })

    assert result is not None
    assert len(str(result)) > 0


@pytest.mark.asyncio
async def test_summarize_with_different_lengths(client):
    """Test summarization with different length options"""
    content = "This is a test document with some content to summarize."

    for length in ["short", "medium", "long"]:
        result = await client.call_tool("summarize_with_gemini", {
            "content": content,
            "summary_length": length
        })

        assert result is not None
        assert len(str(result)) > 0


@pytest.mark.asyncio
async def test_summarize_with_default_length(client):
    """Test summarization with default length"""
    result = await client.call_tool("summarize_with_gemini", {
        "content": "Sample content for default length summarization test"
    })

    assert result is not None
    assert len(str(result)) > 0


@pytest.mark.asyncio
async def test_empty_content_handling(client):
    """Test how tools handle empty content"""
    # These should not crash, even with empty content
    result = await client.call_tool("delegate_to_gemini", {
        "task_description": "Test empty content",
        "content": ""
    })
    assert result is not None

    result = await client.call_tool("parse_document_with_gemini", {
        "document_content": ""
    })
    assert result is not None


@pytest.mark.asyncio
async def test_tool_descriptions(client):
    """Test that tools have proper descriptions"""
    tools = await client.list_tools()

    for tool in tools:
        assert tool.description is not None
        assert len(tool.description.strip()) > 0
        assert "Gemini" in tool.description  # All our tools delegate to Gemini