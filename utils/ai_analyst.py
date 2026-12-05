


import os
import pandas as pd
from dotenv import load_dotenv
from google import genai

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError("GEMINI_API_KEY not found in .env file")

client = genai.Client(api_key=API_KEY)

MODEL_NAME = "gemini-3.5-flash-lite"


# ------------------------------------------
# GEMINI API ERROR HANDLER
# ------------------------------------------

def handle_gemini_error(error):

    error_message = str(error).lower()

    if "429" in error_message or "resource_exhausted" in error_message:
        return "Gemini API limit reached. Please wait and try again."

    elif "401" in error_message or "403" in error_message or "api key" in error_message:
        return "Gemini API authentication failed. Please check your API key."

    elif "503" in error_message or "unavailable" in error_message:
        return "Gemini service is temporarily unavailable. Please try again later."

    elif "timeout" in error_message or "connection" in error_message:
        return "Network connection problem. Please check your internet."

    else:
        return f"Unexpected AI error: {str(error)}"



# ------------------------------------------
# CONVERSATION MEMORY
# ------------------------------------------

def resolve_followup_question(question, conversation_history=None):

    if not conversation_history:
        return question

    history_text = ""

    for message in conversation_history[-10:]:

        role = message.get("role", "")
        content = str(message.get("content", ""))

        if role in ["user", "assistant"] and content:
            history_text += f"{role.upper()}: {content}\n"

    if not history_text:
        return question

    prompt = f"""
You are a question-context assistant.

Previous conversation:
{history_text}

Latest user question:
{question}

Task:
Rewrite the latest question as a standalone question
using relevant context from the previous conversation.

Rules:
- Preserve the user's actual intention.
- Resolve references such as "what about profit?",
  "show its chart", and "compare it".
- Do not answer the question.
- Do not invent dataset columns or values.
- If the latest question is already standalone,
  return it unchanged.
- Return only the rewritten question.
"""

    try:

        response = client.interactions.create(
            model=MODEL_NAME,
            input=prompt
        )

        rewritten = response.output_text.strip()

        return rewritten if rewritten else question

    except Exception as e:

        print(f"Conversation Memory Error: {e}")

        # If memory fails, continue with original question
        return question


# ------------------------------------------
# PYTHON DATA ANALYSIS
# ------------------------------------------

def run_python_analysis(question, df):

    question_lower = question.lower()

    numeric_columns = df.select_dtypes(
        include="number"
    ).columns.tolist()

    categorical_columns = df.select_dtypes(
        exclude="number"
    ).columns.tolist()

    metric = None

    for column in numeric_columns:

        if column.lower() in question_lower:
            metric = column
            break

    group_column = None

    group_phrases = {
        "region": ["region", "regions"],
        "product": ["product", "products"],
        "category": ["category", "categories"],
        "customer_name": ["customer", "customers"],
        "gender": ["gender"],
        "age_group": ["age group", "age"]
    }

    for column in categorical_columns:

        column_lower = column.lower()

        if column_lower in question_lower:
            group_column = column
            break

        for key, phrases in group_phrases.items():

            if column_lower == key:

                if any(
                    phrase in question_lower
                    for phrase in phrases
                ):
                    group_column = column
                    break

        if group_column:
            break

    # Grouped analysis

    if group_column and metric:

        grouped = (
            df.groupby(group_column)[metric]
            .sum()
            .sort_values(ascending=False)
        )

        if any(word in question_lower for word in [
            "highest", "maximum", "max", "top"
        ]):

            return (
                f"Total {metric} by {group_column}:\n"
                f"{grouped.to_string()}\n\n"
                f"Highest {metric}:\n"
                f"{grouped.head(1).to_string()}"
            )

        if any(word in question_lower for word in [
            "lowest", "minimum", "min", "bottom"
        ]):

            lowest = grouped.sort_values(ascending=True)

            return (
                f"Total {metric} by {group_column}:\n"
                f"{grouped.to_string()}\n\n"
                f"Lowest {metric}:\n"
                f"{lowest.head(1).to_string()}"
            )

        return (
            f"Total {metric} by {group_column}:\n"
            f"{grouped.to_string()}"
        )

    # Average

    if any(word in question_lower for word in [
        "average", "mean"
    ]):

        if metric:
            return (
                f"Average {metric}: "
                f"{df[metric].mean():.2f}"
            )

        return df[numeric_columns].mean().to_string()

    # Total

    if any(word in question_lower for word in [
        "total", "sum"
    ]):

        if metric:
            return (
                f"Total {metric}: "
                f"{df[metric].sum():.2f}"
            )

        return df[numeric_columns].sum().to_string()

    # Maximum

    if any(word in question_lower for word in [
        "highest", "maximum", "max"
    ]):

        if metric:
            return f"Maximum {metric}: {df[metric].max()}"

    # Minimum

    if any(word in question_lower for word in [
        "lowest", "minimum", "min"
    ]):

        if metric:
            return f"Minimum {metric}: {df[metric].min()}"

    # Missing values

    if "missing" in question_lower or "null" in question_lower:
        return df.isnull().sum().to_string()

    # Dataset overview

    if "overview" in question_lower or "describe" in question_lower:
        return df.describe().to_string()

    # Fallback

    return f"""
Dataset shape: {df.shape}

Column names:
{list(df.columns)}

Dataset statistics:
{df.describe(include="all").to_string()}

Missing values:
{df.isnull().sum().to_string()}
"""


# ------------------------------------------
# AI DATA ANALYST
# ------------------------------------------

def ask_data_analyst(
    question,
    df,
    conversation_history=None
):

    try:

        contextual_question = resolve_followup_question(
            question,
            conversation_history
        )

        python_result = run_python_analysis(
            contextual_question,
            df
        )

        prompt = f"""
You are a professional AI Data Analyst.

Previous conversation:
{conversation_history or "No previous conversation."}

Original user question:
{question}

Contextualized question:
{contextual_question}

Actual Python analysis result:
{python_result}

Instructions:
- Answer clearly and professionally.
- Use the actual calculated result provided.
- Never invent numbers.
- Never change calculated values.
- Use previous conversation when relevant.
- Answer follow-up questions in context.
- Explain results briefly using business language.
- Respond in the same language as the user's question.
"""

        response = client.interactions.create(
            model=MODEL_NAME,
            input=prompt
        )

        return response.output_text

    except Exception as e:

        return handle_gemini_error(e)
