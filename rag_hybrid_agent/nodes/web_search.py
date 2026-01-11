from tools import web_search


def web_search_node(state):
    results = web_search(state["question"])
    state["web_results"] = results
    return state
