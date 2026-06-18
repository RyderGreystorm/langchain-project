from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.tools import tool
from langchain.messages import HumanMessage
from langchain_ollama import ChatOllama
from langchain_anthropic import ChatAnthropic
from tavily import TavilyClient
from pydantic import BaseModel, Field
from typing import List

tavily = TavilyClient()

load_dotenv()


class Source(BaseModel):
    """Schema for Sources used by the agent to gather answers"""
    url:str = Field(description="The url of the response")


class AgentResponse(BaseModel):
    """Schema for agent response with answer and sources"""
    answer:str = Field(description="The agent's answer")
    sources: List[Source] = Field(default_factory=list, description="List of sources used to generate the agent's response")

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


llm = ChatAnthropic(model="claude-sonnet-4-6")
tools = [search]
agent = create_agent(model=llm, tools=tools, response_format=AgentResponse)


def main():
    print("Hello from project langchain")

    result = agent.invoke({"messages": HumanMessage(content="Search the New York City Area for  2 Ai Ops Engineer Roles and include their salaries")})
    # Extract the final response message only
    final_response = result["messages"][-1].content
    print(final_response)




if __name__ == "__main__":
    main()
