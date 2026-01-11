from agents import Agent, Runner
import asyncio
from dotenv import load_dotenv
from agents.extensions.models.litellm_model import LitellmModel
from model_zoo import claude_4,gemma_local


#claude_4 = LitellmModel(model="anthropic/claude-sonnet-4",
                       # api_key= os.getenv("ANTHROPIC_API_KEY"))

agent_alt = Agent(
    name="Assistant", 
    instructions="You are a helpful assistant",
    model=LitellmModel(model="ollama/gemma3:4b-it-qat", 
                       base_url= "http://localhost:11434"))

agent = Agent(
    name="Assistant", 
    instructions="You are a helpful assistant",
    model=gemma_local
)


result = Runner.run_sync(agent, "Write a haiku about recursion in programming.")
print(result.final_output)

# Code within the code,
# Functions calling themselves,
# Infinite loop's dance.