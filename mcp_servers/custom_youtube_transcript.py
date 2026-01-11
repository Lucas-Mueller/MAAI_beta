"""
Custom YouTube Transcript Server Configuration
Uses youtube-transcript-api through a simple MCP server implementation
"""

from agents.mcp import MCPServerStdio

mcp_youtube_transcript = MCPServerStdio(
    name="youtube-transcript",
    params={
        "command": "npx",
        "args": [
            "-y",
            "youtube-data-mcp-server"
        ]
    }
)