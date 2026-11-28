import os

import tavily
from dotenv import load_dotenv
from langchain_core.runnables import RunnableLambda

load_dotenv()

from langchain.agents import create_agent
from langchain.tools import tool
from langchain_core.messages import HumanMessage
from langchain_ollama import ChatOllama
from tavily import TavilyClient

tavily_client = TavilyClient()


@tool
def search(query: str) -> str:
    """
    Tool that searches over the internet
    Args:
        query: The query to search for
    Returns:
        The rearch result
    """
    print(f"searching for {query}")
    # return tavily.search(query=query)
    res = tavily_client.search(query=query, max_results=3)
    return "\n\n".join(f"{r['title']}: {r['content'][:500]}" for r in res["results"])


llm = ChatOllama(
    model="qwen3:8b",
    # model="llama3.1",
    temperature=0,
    num_ctx=8192,
    reasoning=False,
)

tools = [search]
agent = create_agent(model=llm, tools=tools)
# message = HumanMessage(content="What is the weather in Tokyo?")
message = HumanMessage(
    content="""
        search for 3 jobs postings for an ai engineer using langchain in the bay area on linkedin and list their details
    """
)


def main():
    print("Hello world")

    result = agent.invoke({"messages": [message]})
    from pprint import pprint

    pprint(result, width=100)
    # print(result)


if __name__ == "__main__":
    main()
