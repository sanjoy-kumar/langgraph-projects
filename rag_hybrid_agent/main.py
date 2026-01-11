import asyncio
from graph import app

# 1. Define a main ASYNC function


async def run_agent():
    query = "Who is the current CEO of OpenAI?"
    print(f"--- Executing Query: {query} ---")

    # 2. Use 'ainvoke' and 'await' the result
    result = await app.ainvoke({
        "question": query,
        "vector_results": [],
        "web_results": [],
        "answer": "",
        "critique": "",
        "vector_score": 0,
        "retry_count": 0,
        "max_retries": 2
    })

    # 3. Access the results from the updated State
    print("\nFinal Answer:\n", result.get(
        "answer", "No answer was generated."))

if __name__ == "__main__":
    # 4. Start the Async engine
    asyncio.run(run_agent())
