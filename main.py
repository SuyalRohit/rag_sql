from database import run_query, get_schema
from groq import Groq
import os
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def ask_sql(question):
    schema = get_schema()

    # Step 1: Generate SQL
    prompt = f"""
You are a SQL expert.

Use ONLY the schema below.

Schema:
{schema}

Return ONLY a valid SQL SELECT query.
Do NOT use markdown or backticks.

Question:
{question}
"""

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": prompt}]
    )

    sql_query = response.choices[0].message.content.strip()
    sql_query = clean_sql(sql_query)

    # DEBUG: see generated SQL
    print("\nGenerated SQL:\n", sql_query)

    # Step 2: Validate
    if not sql_query.lower().startswith("select"):
        raise Exception("Only SELECT queries allowed")

    # Step 3: Execute
    result = run_query(sql_query)

    # DEBUG (KEEP THIS — useful later)
    print("\nRaw Result:\n", result)

    # Step 4: Convert to user-friendly answer (LLM)
    explain_prompt = f"""
You are a helpful assistant.

Question:
{question}

SQL Query:
{sql_query}

SQL Result:
{result}

Explain the answer in a clear and simple sentence.
"""

    final_response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": explain_prompt}]
    )

    final_answer = final_response.choices[0].message.content.strip()

    return final_answer


def clean_sql(sql):
    sql = sql.strip()

    if sql.startswith("```"):
        sql = sql.replace("```sql", "").replace("```", "").strip()

    return sql