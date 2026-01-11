from langgraph.graph import END


def critic_router(state):
    if state["critique"] == "fail":
        if state["retry_count"] >= state["max_retries"]:
            return "end"
        return "web_search"  # retry via web
    return "end"
