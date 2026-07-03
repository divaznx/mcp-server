import os
import asyncio
from dotenv import load_dotenv
from mcp_use import MCPAgent, MCPClient
# from langchain_openai import ChatOpenAI
from langchain_ollama import ChatOllama

load_dotenv()

config_file = "browser_mcp.json"

async def run_memory_chat():
    print("Initializing chat...")
    client = MCPClient.from_config_file(config_file)

    llm = ChatOllama(
    model="qwen3:8b",
    base_url="http://localhost:11434",
    temperature=0
)
    
    agent = MCPAgent(
        llm=llm,
        client=client,
        max_steps=5,
        memory_enabled=True #Enables Built-in conversation memory
    )

    print("\n===== Interactive MCP Chat =====")
    print("Type 'exit' or 'quit' to end the conversation")
    print("Type 'clear' to clear the conversation memory")
    print("=" * 10)


    try:
        while True:
            user_input = input("\nYou: ")

            if user_input.lower() in ["exit", "quit"]:
                print("Ending conversation...")
                break

            if user_input.lower() == "clear":
                agent.clear_conversation_history()
                print("Conversation history cleared...")
                continue

            try:
                response = await agent.run(user_input, max_steps=5)
                print(f"\nAssistant: {response}")
            except Exception as e:
                print(f"\nError: {e}")

    finally:
        if client and client.sessions:
            await client.close_all_sessions()


if __name__ == "__main__":
    asyncio.run(run_memory_chat())

# import asyncio
# import os
# from dotenv import load_dotenv
# from langchain_openai import ChatOpenAI
# from mcp_use import MCPAgent, MCPClient

# async def run_airbnb_example():
#     # Load environment variables
#     load_dotenv()

#     # Create MCPClient with Airbnb configuration
#     client = MCPClient.from_config_file(
#         os.path.join(os.path.dirname(__file__), "browser_mcp.json")
#     )

#     # Create LLM - you can choose between different models
#     llm = ChatOpenAI( #Using qwen's model via langchain-openai
#           model="qwen3:8b",
#           base_url=os.getenv("OLLAMA_HOST"),
#           api_key="ollama",
#           temperature=2
#      )

#     # Create agent with the client
#     agent = MCPAgent(llm=llm, client=client, max_steps=30)

#     try:
#         # Run a query to search for accommodations
#         result = await agent.run(
#             "Find me a nice place to stay in Barcelona for 2 adults "
#             "for a week in August. I prefer places with a pool and "
#             "good reviews. Show me the top 3 options.",
#             max_steps=30,
#         )
#         print(f"\nResult: {result}")
#     finally:
#         # Ensure we clean up resources properly
#         if client.sessions:
#             await client.close_all_sessions()

# if __name__ == "__main__":
#     asyncio.run(run_airbnb_example())