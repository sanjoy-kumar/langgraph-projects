from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import os

load_dotenv()
API_KEY = os.getenv("OPENAI_API_KEY")
MODEL = os.getenv("LLM_MODEL")
llm = ChatOpenAI(model=MODEL, temperature=0, api_key=API_KEY)


def critic_node(state):
    prompt = f"""
    Evaluate the following answer.

    Question:
    {state['question']}

    Answer:
    {state['answer']}

    Decide if the answer is sufficient and factual.
    Respond with ONLY one word:
    - pass
    - fail
    """

    decision = llm.invoke(prompt).content.lower().strip()
    state["critique"] = decision

    if "fail" in decision:
        state["retry_count"] += 1

    return state
