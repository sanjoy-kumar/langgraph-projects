# graph.py
from langgraph.graph import StateGraph, END
from state import AgentState
from nodes.router import router_node
from nodes.vector_search import vector_search_node
from nodes.web_search import web_search_node
from nodes.generator import generator_node
from nodes.critic import critic_node
from nodes.critic_router import critic_router
from nodes.hybrid_router import hybrid_router

graph = StateGraph(AgentState)

# Add nodes
graph.add_node("router", router_node)
graph.add_node("vector_search", vector_search_node)
graph.add_node("web_search", web_search_node)
graph.add_node("generate", generator_node)
graph.add_node("critic", critic_node)

# Entry point
graph.set_entry_point("router")

# Start with vector search
graph.add_conditional_edges(
    "router",
    lambda state: "vector_search",
    {"vector_search": "vector_search"}
)

# Hybrid routing after vector search
graph.add_conditional_edges(
    "vector_search",
    hybrid_router,
    {"generate": "generate", "web_search": "web_search"}
)

# Web → Generate
graph.add_edge("web_search", "generate")

# Generate → Critic
graph.add_edge("generate", "critic")

# Critic → Conditional routing
graph.add_conditional_edges(
    "critic",
    critic_router,
    {"web_search": "web_search", "end": END}
)

# Compile graph
app = graph.compile()
