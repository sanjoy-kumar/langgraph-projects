from langchain_community.vectorstores import FAISS
from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv
import os

load_dotenv()

# Initialize embeddings instance (A Python Class)
embeddings = OpenAIEmbeddings(openai_api_key=os.getenv("OPENAI_API_KEY"))

# Load local vector store with security authorization
vector_store = FAISS.load_local(
    "vectors",
    embeddings,
    allow_dangerous_deserialization=True
)

# Convert to an ASYNC function for LangGraph compatibility


async def vector_search_node(state: dict):
    # 'state' is a Dictionary (JSON-like structure)
    question = state.get("question", "")

    # Use the ASYNC version of the search: 'asimilarity_search_with_score'
    # This allows the agent to 'await' the result without freezing the thread
    results = await vector_store.asimilarity_search_with_score(question, k=5)

    # Data Processing: List comprehension to extract content
    state["vector_results"] = [doc.page_content for doc, score in results]

    # FAISS scores are 'distance' based (lower is often better depending on metric)
    state["vector_score"] = max(
        [score for doc, score in results]) if results else 0

    return state
