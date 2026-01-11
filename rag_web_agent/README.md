### This agent can:

- 🧠 Decide when web search is required
- 🌐 Query the web (real-time info)
- 📚 Combine web results + internal knowledge
- 🔁 Loop if information is insufficient
- ✅ Produce grounded answers

### The file structure link together to form a functional agent:

1. The "Brain" (State & Graph)
**state.py:** This is the "shared memory" of your agent. It defines a TypedDict (the State) that all other files read from and write to. Every node in your nodes/ folder expects this state as input.

**graph.py:** This is the orchestrator. It imports every file from the nodes/ folder and links them together using .add_node() and .add_edge(). It defines the logic: "If the critic says the answer is bad, go back to the generator."

2. The "Workers" (nodes/ folder)
The files in this folder are the individual steps of your workflow. They are linked by the logic in graph.py:

**router.py:** Typically the entry point. It decides if the user's query needs a web search or if it can be answered immediately.

**web_search.py:** Uses the functions defined in tools.py to fetch external data.

**generator.py:** Takes the retrieved context and writes the actual response.

**critic.py & critic_router.py:** These act as a quality control loop. They evaluate the generator's output. If it's hallucinated or irrelevant, the critic_router "links" the flow back to the search or generation phase rather than finishing.

3. The "Execution"
**tools.py:** Contains the standalone functions (like a Google Search API or a Scraper) that web_search.py calls.

**main.py:** The entry point for you, the developer. It initializes the graph from graph.py and starts the loop with a user query.

### Agent Flow (Decision-Driven)
```text
User Question
     ↓
Router (Need web search?)
     ↓ yes
Web Search Tool
     ↓
Answer Generator
     ↓
    END
```

### Tech Stack

- LangGraph → agent workflow
- LangChain → tools & LLMs
- Web Search Tool (SerpAPI / Tavily)
- Python
- OpenAI or Local LLM (Llama 3 / Mistral)


### 1️⃣ Install Dependencies

```python
pip install langgraph langchain langchain-openai tavily-python
```

Set environment variables:

```text
export OPENAI_API_KEY="your_openai_key"
export TAVILY_API_KEY="your_tavily_key"
```

(Tavily is optimized for AI web search)

### 2️⃣ Project Structure
```text
rag_web_agent/
├── state.py
├── tools.py
├── nodes/
│   ├── router.py
│   ├── web_search.py
│   └── generator.py
├── graph.py
└── main.py
```

### 3️⃣ Define Shared Agent State

📄 state.py

```python
from typing import TypedDict, List

class AgentState(TypedDict):
    question: str
    web_results: List[str]
    answer: str
```

### 4️⃣ Create Web Search Tool

📄 tools.py

```python
from tavily import TavilyClient
import os

client = TavilyClient(api_key=os.environ["TAVILY_API_KEY"])

def web_search(query: str) -> list[str]:
    response = client.search(
        query=query,
        max_results=5
    )

    return [result["content"] for result in response["results"]]
```

### 5️⃣ Router Node (Agent Decision)

📄 nodes/router.py

The agent decides whether real-time web data is needed.

```python
from langchain_openai import ChatOpenAI

llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)

def router_node(state):
    prompt = f"""
    Decide if the following question requires a web search.
    Answer ONLY one word: yes or no.

    Question: {state['question']}
    """

    decision = llm.invoke(prompt).content.lower()

    if "yes" in decision:
        return "web_search"
    return "generate"
```

### 6️⃣ Web Search Node

📄 nodes/web_search.py

```python
from tools import web_search

def web_search_node(state):
    results = web_search(state["question"])
    state["web_results"] = results
    return state
```

### 7️⃣ Answer Generator Node

📄 nodes/generator.py

```python
from langchain_openai import ChatOpenAI

llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)

def generator_node(state):
    context = "\n\n".join(state.get("web_results", []))

    prompt = f"""
    Use the following web information to answer the question.
    If no web data is provided, answer normally.

    Web Data:
    {context}

    Question:
    {state['question']}
    """

    response = llm.invoke(prompt)
    state["answer"] = response.content
    return state
```

### 8️⃣ Build the LangGraph

📄 graph.py
```python
from langgraph.graph import StateGraph, END
from state import AgentState
from nodes.router import router_node
from nodes.web_search import web_search_node
from nodes.generator import generator_node

graph = StateGraph(AgentState)

# Nodes
graph.add_node("web_search", web_search_node)
graph.add_node("generate", generator_node)

# Entry point
graph.set_entry_point("router")

# Routing
graph.add_conditional_edges(
    "router",
    router_node,
    {
        "web_search": "web_search",
        "generate": "generate"
    }
)

graph.add_edge("web_search", "generate")
graph.add_edge("generate", END)

app = graph.compile()
```

### 9️⃣ Run the Agent

📄 main.py

```python
from graph import app

query = "Who is the current CEO of OpenAI?"

result = app.invoke({
    "question": query,
    "web_results": [],
    "answer": ""
})

print("Answer:\n", result["answer"])

```

### 🧠 Why This Is a TRUE Agent

- ✔ Agent decides when to search
- ✔ Uses live web data
- ✔ Clean separation of reasoning & tools
- ✔ Easily extendable to RAG + DB
- ✔ Supports loops & critics

