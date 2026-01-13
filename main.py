from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.chat_models import init_chat_model
from dataclasses import dataclass
from pydantic import BaseModel
from langchain_tavily import TavilySearch
from dotenv import load_dotenv

load_dotenv()

def main(query):
    tool = TavilySearch()
    response = tool.invoke(query)["results"]
    return response


if __name__ == "__main__":
    query = "who won ipl 2025"
    print(main(query))
