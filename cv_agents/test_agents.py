from agents import Agent, Runner
import asyncio
from dotenv import load_dotenv
from agents.extensions.models.litellm_model import LitellmModel
from cv_agents.model_zoo import gemma_local, claude_4, deepseek_v3,qwen_4B_local

from mcp_servers import mcp_brave, mcp_thinking, mcp_youtube_transcript, mcp_tavily
TEST_AGENT_DESCRIPTION = '''
Task: Create a briefing on the topic of the topic you are given.
Tools:
- Brave Search
- Tavily
- Youtube Transcript
- Sequential Thinking
Use the tools at your disposal to create the briefing.

Workflow:
1. Create a plan for the briefing by using sequential thinking to create a plan for the briefing. 
2. Execute the plan step by step. Adapt if needed. 
3. Return the briefing in a markdown format.

Adhere to the Workflow and start with 1. 

"'''

agent_research = Agent(
    name="Assistant", 
    instructions= TEST_AGENT_DESCRIPTION,
    model="gpt-4.1",
    mcp_servers=[mcp_brave, mcp_thinking, mcp_youtube_transcript, mcp_tavily],
)

agent_transcription = Agent(
    name="Assistant", 
    instructions= "Transcribe stuff using mcp_youtube",
    model="gpt-4.1-nano",
    mcp_servers=[mcp_youtube_transcript],
)



async def research(topic):
    async with mcp_brave, mcp_thinking, mcp_youtube_transcript, mcp_tavily:
        
        result = await Runner.run(agent_research, f"Create an extensive and detailed briefing on the topic of {topic}", max_turns=50)
    print(result.final_output)

async def transcription(link):
    async with mcp_youtube_transcript:
        
        result = await Runner.run(agent_transcription, f"Transcribe and summarize this youtube video using youtube mcp tool {link}", max_turns=20)
    print(result.final_output)

asyncio.run(transcription("https://www.youtube.com/watch?v=boumPwkHr3c"))