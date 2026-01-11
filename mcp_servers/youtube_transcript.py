"""
Youtube Transcript Server Configuration
"""

from agents.mcp import MCPServerStdio

mcp_youtube_transcript = MCPServerStdio(
    name = "youtube-transcript",
    params=  {
      "command": "uvx",
      "args": [
        "--from",
        "git+https://github.com/jkawamoto/mcp-youtube-transcript",
        "mcp-youtube-transcript"
      ]
    }
)
