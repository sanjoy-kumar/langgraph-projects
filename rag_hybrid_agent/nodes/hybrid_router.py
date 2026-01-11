VECTOR_THRESHOLD = 0.75  # base threshold


def hybrid_router(state):
    # dynamic threshold: decrease after retries
    retry_penalty = state.get("retry_count", 0) * 0.1
    threshold = VECTOR_THRESHOLD - retry_penalty

    score = state.get("vector_score", 0)
    if score >= threshold and state.get("vector_results"):
        return "generate"
    return "web_search"
