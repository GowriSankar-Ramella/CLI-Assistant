import os
import asyncio

from langchain_mcp_adapters.client import MultiServerMCPClient
from langgraph.graph import StateGraph, START, END
from .state import AgentState
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from tools.terminal_tool import execute_terminal_command
from langgraph.prebuilt import ToolNode
from langgraph.prebuilt import tools_condition
from pymongo import MongoClient
from langgraph.checkpoint.mongodb import MongoDBSaver


load_dotenv()

Dbclient = MongoClient(
    os.getenv("MONGODB_URI")
)

checkpointer = MongoDBSaver(
    client=Dbclient,
    db_name="ai_terminal_assistant"
)

async def build_graph():

    client = MultiServerMCPClient(
        {
            "filesystem": {
                "command": "npx",
                "args": [
                    "-y",
                    "@modelcontextprotocol/server-filesystem",
                    "."
                ],
                "transport": "stdio"
            }
        }
    )

    mcp_tools = await client.get_tools()

    print("\n=== MCP TOOLS ===\n")

    for tool in mcp_tools:
        print(tool.name)

    tools = [
        *mcp_tools,
        execute_terminal_command
    ]

    tool_node = ToolNode(tools)

    llm = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash"
    )

    llm_with_tools = llm.bind_tools(tools)

    async def chatbot(state: AgentState):
        return {
            "messages": [
                await llm_with_tools.ainvoke(
                    state["messages"]
                )
            ]
        }

    graph_builder = StateGraph(AgentState)

    graph_builder.add_node(
        "chatbot",
        chatbot
    )

    graph_builder.add_node(
        "tools",
        tool_node
    )

    graph_builder.add_edge(
        START,
        "chatbot"
    )

    graph_builder.add_conditional_edges(
        "chatbot",
        tools_condition
    )

    graph_builder.add_edge(
        "tools",
        "chatbot"
    )

    return graph_builder.compile(
        checkpointer=checkpointer
    )

graph = asyncio.run(
    build_graph()
)