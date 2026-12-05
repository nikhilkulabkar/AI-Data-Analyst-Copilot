


import streamlit as st
import pandas as pd

from utils.data_manager import (
    get_active_dataset,
    get_dataset_name
)

from utils.sql_engine import execute_sql_query
from utils.nl_sql import generate_sql_from_question

st.set_page_config(
    page_title="SQL Assistant",
    page_icon="🗃️",
    layout="wide"
)

st.title("🗃️ AI SQL Assistant")

st.caption(
    "Write SQL manually or ask AI to generate SQL for your dataset."
)

df = get_active_dataset()

if df is None:

    st.warning(
        "No dataset available. Upload a dataset from the Home page first."
    )

else:

    st.success(f"Active Dataset: {get_dataset_name()}")

    st.subheader("📊 Dataset Preview")

    st.dataframe(
        df.head(100),
        use_container_width=True
    )

    st.subheader("📋 Available Columns")

    st.write(list(df.columns))

    st.divider()

    st.subheader("🤖 Ask AI to Generate SQL")

    question = st.text_input(
        "Ask a data question in English",
        placeholder="Which product has the highest sales?"
    )

    if st.button(
        "🤖 Generate SQL",
        type="primary"
    ):

        if question.strip():

            with st.spinner("AI is generating SQL..."):

                try:

                    generated_sql = generate_sql_from_question(
                        question,
                        df
                    )

                    st.session_state["generated_sql"] = generated_sql
                    st.session_state["sql_nl_question"] = question

                except Exception as e:

                    st.error(f"SQL generation error: {e}")

        else:

            st.warning("Please enter a question.")

    if "generated_sql" in st.session_state:

        st.subheader("📝 Generated SQL")

        st.code(
            st.session_state["generated_sql"],
            language="sql"
        )

        if st.button("▶️ Execute Generated SQL"):

            try:

                result = execute_sql_query(
                    df,
                    st.session_state["generated_sql"]
                )

                st.session_state["sql_result"] = result

            except Exception as e:

                st.error(f"SQL execution error: {e}")

    st.divider()

    st.subheader("⌨️ Manual SQL Query")

    query = st.text_area(
        "Write your SQL query",
        value="SELECT * FROM dataset LIMIT 10",
        height=150
    )

    if st.button("▶️ Execute Manual SQL"):

        try:

            result = execute_sql_query(
                df,
                query
            )

            st.session_state["sql_result"] = result

        except Exception as e:

            st.error(f"SQL execution error: {e}")

    if "sql_result" in st.session_state:

        st.divider()

        st.subheader("📊 Query Result")

        result = st.session_state["sql_result"]

        if isinstance(result, pd.DataFrame):

            st.dataframe(
                result,
                use_container_width=True
            )

            st.write(
                f"Result rows: {len(result)}"
            )

            csv_data = result.to_csv(
                index=False
            ).encode("utf-8")

            st.download_button(
                "⬇️ Download SQL Result",
                data=csv_data,
                file_name="sql_result.csv",
                mime="text/csv"
            )

        else:

            st.error(result)
