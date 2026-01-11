# nodes/critic.py
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import os

load_dotenv()
llm = ChatOpenAI(model="gpt-4o-mini", temperature=0,
                 api_key=os.getenv("OPENAI_API_KEY"))


def critic_node(state):
    prompt = f"""
Evaluate the following answer for accuracy and sufficiency:

Question: {state['question']}
Answer: {state['answer']}

Vector results are reliable; web results are secondary.

Respond with ONLY one word: pass or fail.
"""
    decision = llm.invoke(prompt).content.lower().strip()
    state["critique"] = decision

    if "fail" in decision:
        state["retry_count"] += 1
    return state
