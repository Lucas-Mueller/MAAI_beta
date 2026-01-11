import agents
from agents.mcp import MCPServerStdio
from agents import Agent, Runner
import os
from dotenv import load_dotenv

load_dotenv()

mcp_thinking = MCPServerStdio(
    name = "sequential-thinking",   
    params={
        "command": "npx",
        "args": [
            "-y",
            "@modelcontextprotocol/server-sequential-thinking"
        ]
    }
)