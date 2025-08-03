import os

### LLM in Locale
# class Config:
#     LLM_MODEL = "llama3.2"  # "deepseek-r1:1.5b"  # "llama3.2" #  "deepseek-r1:1.5b"
#     LLM_MODEL_LOW = "llama3.2"  # "deepseek-r1:1.5b"  # "llama3.2" #  "deepseek-r1:1.5b"
#     AI_API_URL = "http://localhost:11434/v1"
#     AI_API_KEY = "ollama"


class Config:
    LLM_MODEL= "gpt-3.5-turbo"
    LLM_MODEL_LOW= "gpt-4o-mini"
    AI_API_URL = "https://api.openai.com/v1"
    AI_API_KEY = "#"
    
    TAVILY_API_KEY = "#"