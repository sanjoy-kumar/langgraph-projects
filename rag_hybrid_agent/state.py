from typing import TypedDict, List


class AgentState(TypedDict):
    question: str
    vector_results: List[str]
    web_results: List[str]
    answer: str
    critique: str
    vector_score: float
    retry_count: int
    max_retries: int
