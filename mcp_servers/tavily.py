import agents
from agents.mcp import MCPServerStdio
from agents import Agent, Runner
import os
from dotenv import load_dotenv

load_dotenv()

mcp_tavily = MCPServerStdio(
    name = "tavily",   
    params={
        "command": "npx",
        "args": [
            "-y",
            "tavily-mcp@0.2.2"
        ],
        "env": {
            "TAVILY_API_KEY": os.getenv("TAVILY_API_KEY")
        }
    },
    client_session_timeout_seconds=300 
)
