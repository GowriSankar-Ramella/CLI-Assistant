# AI Terminal Assistant

An AI-powered terminal assistant built using LangGraph, Google Gemini, and MCP (Model Context Protocol). The assistant can understand natural language instructions, execute terminal commands, interact with external tools, and maintain conversational memory across sessions using MongoDB checkpointing.

## Features

* Natural language interaction with a terminal
* Powered by Google's Gemini models
* Agentic workflow using LangGraph
* Tool calling support
* Terminal command execution
* Persistent conversation memory using MongoDB
* MCP (Model Context Protocol) integration
* Extensible architecture for adding custom tools and MCP servers

---

## Tech Stack

### AI & Agent Framework

* LangGraph
* LangChain
* Google Gemini (Gemini 2.5 Flash)

### Memory & Persistence

* MongoDB Atlas
* LangGraph MongoDB Checkpointer

### Tooling

* Custom Terminal Execution Tool
* MCP (Model Context Protocol)
* Filesystem MCP Server

### Runtime

* Python 3.14+
* UV Package Manager

---

## Architecture

```text
User
 │
 ▼
LangGraph Agent
 │
 ▼
Chatbot Node (Gemini)
 │
 ▼
Tool Selection
 │
 ▼
ToolNode
 │
 ├── Terminal Tool
 │
 └── MCP Tools
       │
       └── Filesystem MCP Server
```

The agent follows a ReAct-style workflow:

1. User sends a request.
2. Gemini analyzes the request.
3. If a tool is required, Gemini generates a tool call.
4. ToolNode executes the selected tool.
5. Tool output is sent back to Gemini.
6. Gemini generates the final response.

---

## Project Structure

```text
src/
│
├── graph/
│   ├── graph.py
│   └── state.py
│
├── tools/
│   └── terminal_tool.py
│
├── main.py
│
└── .env
```

---

## Memory System

The application uses MongoDB Atlas for checkpointing conversation state.

Benefits:

* Persistent chat history
* Session continuity
* Long-running conversations
* Agent state recovery

The checkpointer stores LangGraph state in MongoDB collections, allowing conversations to survive application restarts.

---

## MCP Integration

This project integrates MCP (Model Context Protocol), allowing the agent to dynamically discover and use external tools.

### Current MCP Server

Filesystem MCP Server

Available tools include:

* read_file
* read_text_file
* read_media_file
* read_multiple_files
* write_file
* edit_file
* create_directory
* list_directory
* list_directory_with_sizes
* directory_tree
* move_file
* search_files
* get_file_info

### Why MCP?

Traditionally, every tool must be manually implemented and registered inside the agent.

With MCP:

* Tools are discovered dynamically
* Integrations become reusable
* Multiple agents can share the same tool servers
* New capabilities can be added without modifying agent code

---

## Installation

### Clone Repository

```bash
git clone <repository-url>
cd ai-terminal-assistant
```

### Install Dependencies

Using UV:

```bash
uv sync
```

Or using pip:

```bash
pip install -r requirements.txt
```

### Configure Environment Variables

Create a `.env` file:

```env
GOOGLE_API_KEY=your_gemini_api_key
MONGODB_URI=your_mongodb_connection_string
```

---

## Running the Application

```bash
uv run python src/main.py
```

Example:

```text
> list all files in current directory

The current directory contains:
- README.md
- pyproject.toml
- src/
- .env
```

---

## Example Use Cases

### Terminal Operations

```text
> show all files in current directory

> create a folder called logs

> display the contents of README.md
```

### File System Operations (via MCP)

```text
> list files in src folder

> read the contents of graph.py

> search for all files containing "MongoDBSaver"
```

---

## Learning Goals

This project was built to explore:

* Agentic AI workflows
* LangGraph state machines
* Tool calling
* MCP (Model Context Protocol)
* Persistent memory
* Human-in-the-loop architectures
* Production-ready AI agent design

