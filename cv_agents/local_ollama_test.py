from agents import Agent, Runner
import asyncio
from dotenv import load_dotenv
from agents.extensions.models.litellm_model import LitellmModel
from cv_agents.model_zoo import gemma_local, claude_4, deepseek_v3, qwen_4B_local, qwen_8B_local
from mcp_servers import mcp_brave, mcp_thinking, mcp_youtube_transcript, mcp_tavily


TEST_AGENT_DESCRIPTION = '''

"'''

agent = Agent(
    name="Assistant", 
    model=qwen_8B_local,
    mcp_servers=[mcp_brave],
)

async def ollama_mcp(prompt):
    async with mcp_brave:
        result = await Runner.run(agent, prompt, max_turns=50)
        print(result.final_output)
        return result



asyncio.run(ollama_mcp("Search for 1 random thing on the internet using the brace mcp server"))
# Code within the code,
# Functions calling themselves,
# Infinite loop's dance.

