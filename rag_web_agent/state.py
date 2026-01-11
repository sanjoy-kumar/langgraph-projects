from typing import TypedDict, List


class AgentState(TypedDict):
    question: str
    web_results: List[str]
    answer: str
    critique: str
    retry_count: int
    max_retries: int
