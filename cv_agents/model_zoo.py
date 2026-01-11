from dotenv import load_dotenv
from agents.extensions.models.litellm_model import LitellmModel
import os
from dotenv import load_dotenv

load_dotenv()

gemma_local = LitellmModel(model="ollama/gemma3:4b-it-qat", 
                       base_url= "http://localhost:11434")

qwen_4B_local = LitellmModel(model="ollama/qwen3:4b", 
                       base_url= "http://localhost:11434")

qwen_8B_local = LitellmModel(model="ollama/qwen3:8b", 
                       base_url= "http://localhost:11434")

claude_4 = LitellmModel(model="anthropic/claude-sonnet-4-20250514",
                        api_key= os.getenv("ANTHROPIC_API_KEY"))

deepseek_v3= LitellmModel(model= "deepseek/deepseek-chat",
                          api_key= os.getenv("DEEPSEEK_API_KEY"))


models = [gemma_local,claude_4,deepseek_v3]