from graph import app

query = "Who is the government chief in Bangladesh now?"

result = app.invoke({
    "question": query,
    "web_results": [],
    "answer": "",
    "critique": "",
    "retry_count": 0,
    "max_retries": 2
})

print("Answer:\n", result["answer"])
