
import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=API_KEY) if API_KEY else None

MODEL_NAME = "gemini-3.5-flash-lite"


def generate_sql_from_question(question, df):

    if client is None:
        return "ERROR: Gemini API key not found."

    if df is None or df.empty:
        return "ERROR: Dataset is empty or unavailable."

    try:

        columns = list(df.columns)

        sample_data = df.head(5).to_dict(orient="records")

        prompt = f"""
You are an expert SQLite SQL generator.

Generate ONE SQLite SELECT query for the user's question.

TABLE NAME:
dataset

AVAILABLE COLUMNS:
{columns}

SAMPLE DATA:
{sample_data}

USER QUESTION:
{question}

RULES:
- Generate SQLite-compatible SQL only.
- Use only the table named dataset.
- Use only the columns provided.
- Generate only SELECT queries.
- Do not generate INSERT, UPDATE, DELETE, DROP, ALTER,
  CREATE, REPLACE, PRAGMA or other modification statements.
- Do not generate multiple SQL statements.
- Return only the SQL query.
- Do not use markdown code blocks.
- Do not add explanations.
"""

        response = client.interactions.create(
            model=MODEL_NAME,
            input=prompt
        )

        sql_query = response.output_text.strip()

        sql_query = sql_query.replace(
            "```sql", ""
        ).replace(
            "```", ""
        ).strip()

        return sql_query

    except Exception as e:

        return f"ERROR: SQL generation failed: {e}"
