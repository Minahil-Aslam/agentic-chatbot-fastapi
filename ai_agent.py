from dotenv import load_dotenv
load_dotenv()

#step1: setup API Keys for Groq, openai and Tavily
import os

GROQ_API_KEY=os.environ.get("GROQ_API_KEY")
TAVILY_API_KEY=os.environ.get("TAVILY_API_KEY")
OPENAI_API_KEY=os.environ.get("OPENAI_API_KEY")

#step2 : setup llm and tool
from langchain_groq import ChatGroq
from langchain_openai import ChatOpenAI
from langchain_community.tools.tavily_search import TavilySearchResults

openai_llm=ChatOpenAI(model="gpt-4o-mini")
groq_llm=ChatGroq(model="openai/gpt-oss-120b")

search_tool=TavilySearchResults(max_results=2)

#step3:  Setup AI Agent with Search tool functionality

from langchain.agents import create_agent
from langchain_core.messages.ai import AIMessage

system_prompt="Act as an AI agent who is smart and friendly Answer in at most 3 short bullets"


def get_response_from_ai_agent(llm_id, query, allow_search, system_prompt, provider):
    provider = provider.strip().lower()

    if provider == "groq":
        llm = ChatGroq(model=llm_id)
    elif provider == "openai":
        llm = ChatOpenAI(model=llm_id)
    else:
        raise ValueError(f"Unsupported model provider: {provider}")

    tools = [TavilySearchResults(max_results=2)] if allow_search else []
    agent = create_agent(
        model=llm,
        tools=tools,
        system_prompt=system_prompt,
    )

    if isinstance(query, str):
        query = [query]

    state = {
        "messages": [{"role": "user", "content": text} for text in query]
    }
    response = agent.invoke(state)
    return response["messages"][-1].content



