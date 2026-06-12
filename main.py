from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.tools import tool
from langchain.messages import HumanMessage
from langchain_ollama import ChatOllama
from tavily import TavilyClient

tavily = TavilyClient()

load_dotenv()

@tool
def search(query: str) -> str:
    """
    This function searches the internet
    Args:
        query: The query to search on the internet
    Returns:
        The search result
    """

    print(f"Search for {query}")
    return tavily.search(query=query)


llm = ChatOllama(model="gpt-oss:20b")
tools = [search]
agent = create_agent(model=llm, tools=tools)


def main():
    print("Hello from project langchain")

    result = agent.invoke({"messages": HumanMessage(content="Search the New York City Area for  2 Ai Ops Engineer Roles and include their salaries")})
    # Extract the final response message only
    final_response = result["messages"][-1].content
    print(final_response)




if __name__ == "__main__":
    main()
