[![LangChain](https://img.shields.io/badge/LangChain-0.2.0-FFFFFF?logo=langchain&logoColor=black)](https://www.langchain.com/)
[![LangGraph](https://img.shields.io/badge/LangGraph-0.1.0-blue)](https://langchain-ai.github.io/langgraph/)
[![Gradio](https://img.shields.io/badge/Gradio-4.40.0-FF7600?logo=gradio&logoColor=white)](https://www.gradio.app/)
[![Gemini](https://img.shields.io/badge/Gemini-2.5_Flash-8E75B2?logo=google-gemini&logoColor=white)](https://ai.google.dev/)
[![Serper](https://img.shields.io/badge/Serper-API-4285F4?logo=google&logoColor=white)](https://serper.dev/)
[![Pushover](https://img.shields.io/badge/Pushover-API-E92063)](https://pushover.net/)
[![Python](https://img.shields.io/badge/Python-3.11-3776AB?logo=python&logoColor=white)](https://www.python.org/)

# 🤖 Agentic AI Chatbot

This project demonstrates how to build a smart, agentic chatbot using a powerful combination of `LangChain`, `LangGraph`, and Google's `Gemini` model. The chatbot can perform actions like searching the web and sending push notifications.

---

## ✨ How it Works

The core of our chatbot is a state machine built with `LangGraph`. Think of it as a flowchart that decides what to do based on your messages.

### 🧠 The Graph's Memory (`State`)

We define a `StateDict` which acts as the chatbot's memory. It's a simple dictionary that holds the list of `messages` exchanged between you and the bot. This state is passed around the graph, so every part of the system knows the full conversation history.

```python
class StateDict(TypedDict):
    messages: Annotated[list, add_messages]
```

### 📦 Nodes: The Action Takers

Nodes are the building blocks of our graph. They are functions that perform specific tasks. We have two main nodes:

1.  **`chatbot` Node 🤖:** This is the brain. It takes the current conversation state (`messages`) and passes it to the Gemini LLM. The LLM then decides whether to respond directly or to use a tool.
2.  **`tools` Node 🛠️:** This is the worker. If the LLM decides to use a tool, this node is called to execute it.

### 🛤️ Edges: The Decision Paths

Edges connect the nodes and define the flow of the conversation. The most important edge in our graph is a **conditional edge**.

-   After the `chatbot` node runs, this edge checks the LLM's response.
    -   If the LLM provided a regular text response, the conversation ends for that turn. 🔚
    -   If the LLM requested a tool (like "Search" or "Push_Notification"), the edge directs the flow to the `tools` node. ➡️🛠️
-   After the `tools` node runs, a simple edge directs the flow back to the `chatbot` node, so the LLM can respond using the tool's output. ➡️🤖

This loop allows the chatbot to use tools in a cyclical, agent-like manner until it has a final answer for you.

### 💾 Checkpointer: Persistent Memory

To remember the conversation across multiple interactions, we use a `MemorySaver`. This "checkpointer" automatically saves the state of the graph after each step. This way, you can have a continuous conversation without the bot forgetting what you said before.

### 🛠️ The Tools

The agent has access to special functions (tools) to interact with the outside world:

1.  **Serper API 🕵️‍♂️:** A super-fast Google Search API. When the chatbot needs up-to-date information, it uses this tool to find answers on the internet.
2.  **Pushover 📱:** A service for sending push notifications. The chatbot can use this tool to send a message directly to your phone.

---

## 🚀 Getting Started

### 1. Setup

-   Clone this repository.
-   Create a `.env` file and add your API keys:
    ```
    GOOGLE_API_KEY="YOUR_GEMINI_API_KEY"
    SERPER_API_KEY="YOUR_SERPER_API_KEY"
    PUSHOVER_TOKEN="YOUR_PUSHOVER_APP_TOKEN"
    PUSHOVER_USER="YOUR_PUSHOVER_USER_KEY"
    ```
-   Install the required Python packages:
    ```bash
    uv pip install -r requirements.txt
    ```

### 2. Run the Chatbot

-   Execute the main script:
    ```bash
    python main.py
    ```
-   A Gradio interface will launch in your browser where you can start chatting!
