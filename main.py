from dotenv import load_dotenv
from openai import OpenAI
from src.utils import check_api_key
from src.agents import reviewer_agent, researcher_agent

# load environment variables
load_dotenv()

check_api_key("OPENAI_API_KEY")
check_api_key("GEMINI_API_KEY")
