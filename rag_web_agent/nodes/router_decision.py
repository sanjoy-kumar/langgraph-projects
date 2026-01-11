from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import os

load_dotenv()
API_KEY = os.getenv("OPENAI_API_KEY")
MODEL = os.getenv("LLM_MODEL")
llm = ChatOpenAI(model=MODEL, temperature=0, api_key=API_KEY)


def router_decision(state):
    prompt = f"""
    Decide if the following question requires a web search.
    Answer ONLY one word: yes or no.

    Question: {state['question']}
    """

    decision = llm.invoke(prompt).content.lower().strip()

    # MUST RETURN STRING KEY — NEVER RETURN DICT
    if "yes" in decision:
        return "web_search"
    return "generate"
