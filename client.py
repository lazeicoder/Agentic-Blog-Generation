from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain.agents import create_agent
from langchain_groq import ChatGroq
# from src.llms.groqllm import GroqLLM
import asyncio

from dotenv import load_dotenv
load_dotenv()

async def main():
    client = MultiServerMCPClient(
        { 
            "postgres": {
			    "command": "uv",
			    "args": [
				    "run",
				    "postgres-mcp",
				    "--access-mode=unrestricted"
			    ],
			    "env": {
				    "DATABASE_URI": "postgresql://agentic:Anurag2004@localhost:5432/blog"
			    },
			    "transport": "stdio"
		    }
        }
    )

    import os 
    os.environ["GROQ_API_KEY"] = os.getenv("GROQ_API_KEY")

    tools = await client.get_tools()
    model = ChatGroq(model="qwen/qwen3-32b")

    # model = GroqLLM().get__llm()

    agent = create_agent(
        model, 
        tools
    )

    query_response = await agent.ainvoke(
        {
            "messages": [{
                "role": "user",
                "content": "print the last 2 data from the table customersdummy"
            }]
        }
    )

    print("Query Response:", query_response['messages'][-1].content)


asyncio.run(main())