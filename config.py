import os
from dotenv import load_dotenv

load_dotenv() # load environment variables from .env file

# Setup LLM configuration
LLM_CONFIG = {
    "config_list": [
        {
            "model": "gpt-4",
            "api_key": os.getenv("OPENAI_API_KEY"),
        }
    ],
    "temperature": 0.2,  # Low temperature = consistent, focused responses
}