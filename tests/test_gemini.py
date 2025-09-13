#!/usr/bin/env python3
"""Simple test script to verify Gemini delegation tools work"""

import pytest
from fastmcp import Client
from mcp_tools.server import mcp

@pytest.mark.asyncio
async def test_basic_delegation():
    """Test basic delegation functionality"""
    test_content = """
    This is a sample document for testing.
    It contains multiple paragraphs with different information.

    Key points:
    - Point A: Important information about topic X
    - Point B: Critical details about topic Y
    - Point C: Essential facts about topic Z

    Conclusion: This document demonstrates the parsing capability.
    """

    print("🔧 Testing basic delegation...")
    async with Client(mcp) as client:
        result = await client.call_tool("delegate_to_gemini", {
            "task_description": "Extract the key points from this document",
            "content": test_content
        })
    print("✅ Result:", str(result)[:200] + "..." if len(str(result)) > 200 else str(result))
    return result

@pytest.mark.asyncio
async def test_document_parsing():
    """Test document parsing tool"""
    test_doc = """
    MEETING MINUTES - Q4 Planning Session
    Date: December 15, 2024
    Attendees: Alice Smith (PM), Bob Johnson (Dev), Carol Williams (Design)

    Agenda Items:
    1. Review Q3 performance metrics
    2. Set Q4 objectives and key results (OKRs)
    3. Resource allocation discussion

    Decisions Made:
    - Increase development team by 2 engineers
    - Focus on mobile app performance improvements
    - Launch beta testing program in January

    Action Items:
    - Alice: Draft job descriptions by Dec 20
    - Bob: Create performance improvement roadmap
    - Carol: Design beta testing UI mockups
    """

    print("\n📄 Testing document parsing...")
    async with Client(mcp) as client:
        result = await client.call_tool("parse_document_with_gemini", {
            "document_content": test_doc,
            "parsing_instructions": "Focus on extracting action items and decisions made"
        })
    print("✅ Result:", str(result)[:200] + "..." if len(str(result)) > 200 else str(result))
    return result

@pytest.mark.asyncio
async def test_code_analysis():
    """Test code analysis tool"""
    test_code = '''
def fibonacci(n):
    if n <= 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fibonacci(n-1) + fibonacci(n-2)

# This could be optimized with memoization
result = fibonacci(10)
print(result)
    '''

    print("\n💻 Testing code analysis...")
    async with Client(mcp) as client:
        result = await client.call_tool("analyze_code_with_gemini", {
            "code_content": test_code,
            "analysis_type": "performance optimization"
        })
    print("✅ Result:", str(result)[:200] + "..." if len(str(result)) > 200 else str(result))
    return result

@pytest.mark.asyncio
async def test_summarization():
    """Test summarization tool"""
    long_text = """
    Artificial Intelligence (AI) has revolutionized numerous industries over the past decade.
    From healthcare to finance, from transportation to entertainment, AI technologies have
    transformed how we work, live, and interact with the world around us.

    In healthcare, AI has enabled more accurate diagnoses through image recognition,
    predictive analytics for patient outcomes, and personalized treatment plans. Machine
    learning algorithms can now detect patterns in medical data that human doctors might miss.

    The financial sector has embraced AI for fraud detection, algorithmic trading, and
    risk assessment. Banks use AI to analyze customer behavior, detect suspicious transactions,
    and automate customer service through chatbots.

    Transportation has seen the emergence of autonomous vehicles, traffic optimization systems,
    and predictive maintenance for aircraft and trains. These applications promise to make
    transportation safer, more efficient, and more sustainable.

    However, the rapid advancement of AI also raises important ethical questions about job
    displacement, privacy, bias in algorithms, and the need for proper governance and regulation.
    """

    print("\n📝 Testing summarization...")
    async with Client(mcp) as client:
        result = await client.call_tool("summarize_with_gemini", {
            "content": long_text,
            "summary_length": "short"
        })
    print("✅ Result:", str(result)[:200] + "..." if len(str(result)) > 200 else str(result))
    return result

def run_all_tests():
    """Run all tests and show results"""
    print("🚀 MCP Tools Test Suite")
    print("=" * 50)

    try:
        test_basic_delegation()
        test_document_parsing()
        test_code_analysis()
        test_summarization()
        print("\n🎉 All tests completed!")
    except Exception as e:
        print(f"\n❌ Test failed: {e}")

if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1:
        test_name = sys.argv[1]
        if test_name == "delegate":
            test_basic_delegation()
        elif test_name == "parse":
            test_document_parsing()
        elif test_name == "analyze":
            test_code_analysis()
        elif test_name == "summarize":
            test_summarization()
        else:
            print("Available tests: delegate, parse, analyze, summarize")
    else:
        run_all_tests()