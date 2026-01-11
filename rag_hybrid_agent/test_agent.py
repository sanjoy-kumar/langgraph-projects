import asyncio
from graph import app


async def run_test():
    # Example questions to test your Hybrid RAG agent
    test_queries = [
        "Who founded OpenAI?",
        "What is reinforcement learning?",
        "Explain Python decorators.",
        "Latest trends in artificial intelligence.",
        "What is cloud computing?",
    ]

    # Run the agent for each query
    for i, query in enumerate(test_queries, 1):
        print(f"\n--- Query {i}: {query} ---\n")

        # FIX: Added 'await' and switched to 'ainvoke'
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

        print("Answer:\n", result.get("answer", "No answer generated."))
        print("\nVector Score:", result.get("vector_score"))
        print("Retry Count:", result.get("retry_count"))
        print("Critique:", result.get("critique"))
        print("-" * 60)

if __name__ == "__main__":
    # The 'asyncio.run' starts the event loop required for ainvoke to work
    asyncio.run(run_test())
