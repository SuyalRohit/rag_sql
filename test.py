from main import run_sql_rag

question = "How many customers are active?"

result = run_sql_rag(question)

print("\nFinal Answer:", result)