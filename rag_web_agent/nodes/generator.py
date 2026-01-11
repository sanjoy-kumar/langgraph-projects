from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import os

load_dotenv()
API_KEY = os.getenv("OPENAI_API_KEY")
MODEL = os.getenv("LLM_MODEL")
llm = ChatOpenAI(model=MODEL, temperature=0, api_key=API_KEY)


def generator_node(state):
    context = "\n\n".join(state.get("web_results", []))

    prompt = f"""
    Use the following web information to answer the question.
    If no web data is provided, answer normally.

    Web Data:
    {context}

    Question:
    {state['question']}
    """

    response = llm.invoke(prompt)
    state["answer"] = response.content
    return state
