def critic_router(state):
    if "fail" in state["critique"]:
        if state["retry_count"] >= state["max_retries"]:
            state["answer"] += "\n\n(Note: Answer may be limited due to lack of reliable data.)"
            return "end"        # force stop
        return "web_search"     # retry
    return "end"
