import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

load_dotenv()

print("Base URL:", os.getenv("OLLAMA_HOST"))

llm = ChatOpenAI(
    model="qwen3:8b",
    base_url=os.getenv("OLLAMA_HOST"),
    api_key="ollama",
)

response = llm.invoke("Say hello")

print(response.content)