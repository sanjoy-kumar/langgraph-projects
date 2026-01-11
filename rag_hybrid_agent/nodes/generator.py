# nodes/generator.py
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import os

load_dotenv()
llm = ChatOpenAI(model="gpt-4o-mini", temperature=0,
                 api_key=os.getenv("OPENAI_API_KEY"))


def generator_node(state):
    vector_context = "\n".join(state.get("vector_results", []))
    web_context = "\n".join(state.get("web_results", []))

    prompt = f"""
You are an expert assistant.

Vector knowledge (highly reliable):
{vector_context}

Web knowledge (secondary):
{web_context}

Question: {state['question']}

Answer strategy:
1. Prefer vector knowledge when available.
2. Only use web info if vector knowledge is insufficient.
3. Be concise, factual, and mention the source if possible.

Provide your final answer only.
"""
    response = llm.invoke(prompt).content
    state["answer"] = response
    return state
