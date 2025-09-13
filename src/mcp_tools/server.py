# server.py
from fastmcp import FastMCP

mcp = FastMCP("Demo 🚀")


@mcp.tool
def delegate_to_gemini(
    task_description: str, content: str, model: str = "gemini-1.5-pro"
) -> str:
    """Delegate a task to Gemini CLI for processing large documents or complex analysis"""
    return _delegate_to_gemini(task_description, content, model)


def _delegate_to_gemini(
    task_description: str, content: str, model: str = "gemini-1.5-pro"
) -> str:
    """Internal delegation function - actual implementation"""
    import json
    import os
    import subprocess
    import tempfile

    try:
        # Create a structured prompt for Gemini
        prompt = f"""Task: {task_description}

Content to process:
{content}

Please provide a detailed response addressing the task above."""

        # Write content to temporary file if it's large
        with tempfile.NamedTemporaryFile(
            mode="w", delete=False, suffix=".txt"
        ) as temp_file:
            temp_file.write(prompt)
            temp_file_path = temp_file.name

        try:
            # Call Gemini CLI
            result = subprocess.run(
                ["gemini", "chat", "--model", model, "--file", temp_file_path],
                capture_output=True,
                text=True,
                timeout=120,
            )

            if result.returncode == 0:
                return result.stdout.strip()
            else:
                return f"Error calling Gemini CLI: {result.stderr}"

        finally:
            # Clean up temp file
            os.unlink(temp_file_path)

    except subprocess.TimeoutExpired:
        return "Error: Gemini CLI call timed out after 2 minutes"
    except FileNotFoundError:
        return "Error: Gemini CLI not found. Please install it with: pip install google-generativeai"
    except Exception as e:
        return f"Error: {str(e)}"


@mcp.tool
def parse_document_with_gemini(
    document_content: str, parsing_instructions: str = ""
) -> str:
    """Parse and extract information from large documents using Gemini"""
    task = f"Parse and extract key information from this document. {parsing_instructions}".strip()
    return _delegate_to_gemini(task, document_content)


@mcp.tool
def analyze_code_with_gemini(
    code_content: str, analysis_type: str = "general review"
) -> str:
    """Analyze code using Gemini for complex analysis tasks"""
    task = f"Perform a {analysis_type} of this code. Provide insights, suggestions, and identify potential issues."
    return _delegate_to_gemini(task, code_content)


@mcp.tool
def summarize_with_gemini(content: str, summary_length: str = "medium") -> str:
    """Summarize large content using Gemini"""
    task = f"Create a {summary_length} summary of this content, highlighting the key points and main ideas."
    return _delegate_to_gemini(task, content)


if __name__ == "__main__":
    mcp.run()
