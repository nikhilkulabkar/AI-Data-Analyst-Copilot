
import os
import pandas as pd
from dotenv import load_dotenv
from google import genai

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=API_KEY) if API_KEY else None

MODEL_NAME = "gemini-3.5-flash-lite"


def generate_business_insights(df):

    if client is None:
        return "Gemini API key not found. Check your .env file."

    if df is None or df.empty:
        return "Please provide a valid dataset."

    try:

        numeric_df = df.select_dtypes(include="number")

        categorical_df = df.select_dtypes(
            include=["object", "category", "string"]
        )

        numeric_summary = (
            numeric_df.describe().round(2).to_string()
            if not numeric_df.empty
            else "No numeric columns available."
        )

        categorical_summary = {}

        for column in categorical_df.columns:

            categorical_summary[column] = (
                categorical_df[column]
                .value_counts()
                .head(10)
                .to_dict()
            )

        missing_summary = df.isnull().sum().to_dict()

        dataset_context = f"""
        DATASET SHAPE:
        {df.shape}

        COLUMN NAMES:
        {list(df.columns)}

        DATA TYPES:
        {df.dtypes.astype(str).to_dict()}

        NUMERIC STATISTICS:
        {numeric_summary}

        TOP CATEGORICAL VALUES:
        {categorical_summary}

        MISSING VALUES:
        {missing_summary}

        SAMPLE DATA:
        {df.head(20).to_string(index=False)}
        """

        prompt = f"""
You are a Senior Data Analyst and Business Intelligence Consultant.

Analyze the provided dataset and generate a professional
business insights report.

REPORT STRUCTURE:

1. Executive Summary
   - Brief overview of the dataset and key observations.

2. Key Findings
   - Identify 5 important findings.
   - Include numerical evidence wherever available.

3. Trends and Patterns
   - Identify meaningful patterns in the data.
   - Avoid unsupported claims.

4. Business Risks
   - Identify possible business risks or problems.
   - Clearly distinguish observed facts from assumptions.

5. Business Recommendations
   - Provide 5 actionable recommendations.
   - Make recommendations practical and specific.

6. Conclusion
   - Provide a short final conclusion.

RULES:

- Use only the provided dataset information.
- Do not invent data, numbers or trends.
- If information is insufficient, mention the limitation.
- Use clear, professional language.
- Format the report using Markdown.
- Make the report suitable for a business presentation.

DATASET CONTEXT:

{dataset_context}
"""

        response = client.interactions.create(
            model=MODEL_NAME,
            input=prompt
        )

        return response.output_text

    except Exception as e:

        return f"Business Insights Error: {e}"
