import gradio as gr
import requests
import os
from typing import Annotated, TypedDict
from langgraph.graph import StateGraph, START
from langgraph.graph.message import add_messages
from langgraph.prebuilt import ToolNode, tools_condition
from langgraph.checkpoint.memory import MemorySaver
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_community.utilities import GoogleSerperAPIWrapper
from langchain_core.tools import Tool
from dotenv import load_dotenv
from IPython.display import Image, display


load_dotenv(override=True)

serper = GoogleSerperAPIWrapper()

tool_search = Tool(
    name="Search",
    func=serper.run,
    description="Useful for when you need to answer questions about current events or find specific information online.",
)

pushover_token = os.getenv("PUSHOVER_TOKEN")
pushover_user = os.getenv("PUSHOVER_USER")
pushover_url = "https://api.pushover.net/1/messages.json"

def push(text: str):
    """Send a push notification using Pushover."""
    requests.post(pushover_url, data={
        "token": pushover_token,
        "user": pushover_user,
        "message": text
    })
    
tool_push = Tool(
    name="Push_Notification",
    func=push,
    description="Useful for sending push notifications to the user's device.",
)

tools = [tool_search, tool_push]

class StateDict(TypedDict):
    messages: Annotated[list, add_messages]
    
graph_builder = StateGraph(StateDict)

llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0)
llm_with_tools = llm.bind_tools(tools)

memory = MemorySaver()

def chatbot(state: StateDict):
    return {
        "messages": [
            llm_with_tools.invoke(state["messages"])
        ]
    }
    
# Create graph nodes
graph_builder.add_node("chatbot", chatbot)
graph_builder.add_node("tools", ToolNode(tools=tools))

# Define edges
graph_builder.add_conditional_edges("chatbot", tools_condition, "tools")

# Connect start to chatbot
graph_builder.add_edge("tools", "chatbot")
graph_builder.add_edge(START, "chatbot")

# Compile
graph = graph_builder.compile(checkpointer=memory)
# display(Image(graph.get_graph().draw_mermaid_png()))

import uuid

# ... (rest of the file)

def chat(user_input: str, history):
    thread_id = 1
    result = graph.invoke(
        {"messages": [{"role": "user", "content": user_input}]},
        config={"configurable": {"thread_id": thread_id}},
    )
    return result["messages"][-1].content

gr.ChatInterface(chat).launch()
