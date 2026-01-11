from langgraph.graph import StateGraph, END
from state import AgentState
from nodes.router import router_node
from nodes.router_decision import router_decision
from nodes.web_search import web_search_node
from nodes.generator import generator_node
from nodes.critic import critic_node
from nodes.critic_router import critic_router

graph = StateGraph(AgentState)

# Nodes
graph.add_node("router", router_node)
graph.add_node("web_search", web_search_node)
graph.add_node("generate", generator_node)
graph.add_node("critic", critic_node)

# Entry
graph.set_entry_point("router")

# ✅ CONDITIONAL ROUTING USES A DIFFERENT FUNCTION
graph.add_conditional_edges(
    "router",
    router_decision,
    {
        "web_search": "web_search",
        "generate": "generate",
    }
)


# Main flow
graph.add_edge("web_search", "generate")
graph.add_edge("generate", "critic")

# Critic decision
graph.add_conditional_edges(
    "critic",
    critic_router,
    {
        "web_search": "web_search",
        "end": END,
    }
)

app = graph.compile()
