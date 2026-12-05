


import streamlit as st
import pandas as pd

from utils.data_manager import (
    get_active_dataset,
    get_dataset_name
)

from tools.agent_engine import (
    run_agent,
    classify_user_intent,
    detect_columns
)

from tools.chart_tools import (
    recommend_chart,
    create_chart
)


# ------------------------------------------
# PAGE CONFIGURATION
# ------------------------------------------

st.set_page_config(
    page_title="AI Agent",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 AI Data Analyst Agent")

st.caption(
    "Your intelligent data assistant — analyze, visualize, "
    "clean and generate insights from your dataset."
)


# ------------------------------------------
# HELPER FUNCTIONS
# ------------------------------------------

def get_next_action(tool_name):

    tool = str(tool_name).lower()

    if "clean" in tool:
        return (
            "Your dataset is cleaned. You can now ask for "
            "charts, business insights or data analysis."
        )

    elif "sql" in tool:
        return (
            "You can ask another SQL question or explore "
            "the results with charts."
        )

    elif "chart" in tool:
        return (
            "Try comparing another category, region or metric "
            "using a different visualization."
        )

    elif "business" in tool or "insight" in tool:
        return (
            "You can explore the reasons behind these trends "
            "or generate a detailed report."
        )

    elif "report" in tool:
        return (
            "You can continue analyzing the dataset or generate "
            "visualizations for your report."
        )

    else:
        return (
            "Ask another question about your dataset to continue "
            "your analysis."
        )


def display_validation(validation, key_prefix):

    if not isinstance(validation, dict):
        return

    st.subheader("🔍 Cleaning Validation Report")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Missing Values Before",
            validation.get("original_missing_values", 0)
        )

    with col2:
        st.metric(
            "Missing Values After",
            validation.get("cleaned_missing_values", 0)
        )

    with col3:
        st.metric(
            "Rows Removed",
            validation.get("rows_removed", 0)
        )

    col4, col5 = st.columns(2)

    with col4:
        st.write(
            "**Duplicate Rows Before:**",
            validation.get("original_duplicates", 0)
        )

    with col5:
        st.write(
            "**Duplicate Rows After:**",
            validation.get("cleaned_duplicates", 0)
        )

    if validation.get("validation_passed", False):
        st.success("Cleaning validation passed!")
    else:
        st.warning("Some data quality issues still remain.")


def display_cleaned_dataset(cleaned_df, key_prefix):

    if not isinstance(cleaned_df, pd.DataFrame):
        return

    st.divider()
    st.subheader("🧹 Cleaned Dataset")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Cleaned Rows", len(cleaned_df))

    with col2:
        st.metric("Columns", len(cleaned_df.columns))

    with col3:
        st.metric(
            "Remaining Missing Values",
            int(cleaned_df.isnull().sum().sum())
        )

    st.dataframe(
        cleaned_df.head(20),
        use_container_width=True
    )

    st.download_button(
        "⬇️ Download Cleaned CSV",
        data=cleaned_df.to_csv(index=False).encode("utf-8"),
        file_name="cleaned_dataset.csv",
        mime="text/csv",
        key=f"{key_prefix}_cleaned_download"
    )


def display_sql_results(sql_result, key_prefix):

    if isinstance(sql_result, pd.DataFrame):

        st.subheader("📊 SQL Query Results")

        st.dataframe(
            sql_result,
            use_container_width=True
        )

        st.download_button(
            "⬇️ Download SQL Results CSV",
            data=sql_result.to_csv(index=False).encode("utf-8"),
            file_name="sql_results.csv",
            mime="text/csv",
            key=f"{key_prefix}_sql_download"
        )

    elif sql_result is not None:
        st.error(str(sql_result))


def display_chart(chart_info, df, key_prefix):

    if not isinstance(chart_info, dict):
        return

    try:

        fig = create_chart(
            df,
            chart_info["chart_type"],
            chart_info["x_column"],
            chart_info["y_column"]
        )

        st.subheader("📊 Generated Visualization")

        st.plotly_chart(
            fig,
            use_container_width=True,
            key=f"{key_prefix}_chart"
        )

    except Exception as e:
        st.error(f"Chart display error: {e}")


# ------------------------------------------
# LOAD DATASET
# ------------------------------------------

df = get_active_dataset()

if df is None:

    st.warning(
        "No dataset loaded. Please upload your dataset "
        "from the Home page first."
    )

    st.stop()


st.success(f"Active Dataset: {get_dataset_name()}")

st.write(
    f"Dataset contains **{df.shape[0]} rows** "
    f"and **{df.shape[1]} columns**."
)

st.divider()


# ------------------------------------------
# CHAT SESSION
# ------------------------------------------

if "agent_messages" not in st.session_state:
    st.session_state["agent_messages"] = []


col1, col2 = st.columns([5, 1])

with col1:
    st.subheader("💬 Agent Chat")

with col2:

    if st.button("🗑️ Clear Chat"):

        st.session_state["agent_messages"] = []
        st.rerun()


# ------------------------------------------
# DATA CLEANING SETTINGS
# ------------------------------------------

with st.expander("⚙️ Data Cleaning Settings"):

    st.subheader("Numeric Missing Values")

    numeric_method = st.selectbox(
        "Select Numeric Method",
        ["mean", "median", "zero"],
        index=0
    )

    st.subheader("Categorical Missing Values")

    categorical_method = st.selectbox(
        "Select Categorical Method",
        ["mode", "unknown"],
        index=0
    )

    st.subheader("Duplicate Rows")

    remove_duplicate_rows = st.checkbox(
        "Remove Duplicate Rows",
        value=True
    )


st.divider()


# ------------------------------------------
# DISPLAY CHAT HISTORY
# ------------------------------------------

for message_index, message in enumerate(
    st.session_state["agent_messages"]
):

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

        if message["role"] == "assistant":

            # TOOL NAME
            if message.get("tool"):

                st.caption(
                    f"🔧 Tool Used: {message['tool']}"
                )

            # EXECUTION STATUS
            if message.get("success") is True:

                st.success("Execution Status: Successful")

            elif message.get("success") is False:

                st.error("Execution Status: Failed")

            # SQL QUERY
            if message.get("sql"):

                with st.expander("📝 Generated SQL"):

                    st.code(
                        message["sql"],
                        language="sql"
                    )

            # SQL RESULTS
            if message.get("sql_result") is not None:

                display_sql_results(
                    message["sql_result"],
                    f"history_{message_index}"
                )

            # CLEANING VALIDATION
            if message.get("validation"):

                display_validation(
                    message["validation"],
                    f"history_{message_index}"
                )

            # CLEANED DATASET
            if isinstance(message.get("cleaned_df"), pd.DataFrame):

                display_cleaned_dataset(
                    message["cleaned_df"],
                    f"history_{message_index}"
                )

            # CHART
            if message.get("chart"):

                display_chart(
                    message["chart"],
                    df,
                    f"history_{message_index}"
                )

            # NEXT ACTION
            if message.get("next_action"):

                st.info(
                    f"💡 Suggested Next Step: "
                    f"{message['next_action']}"
                )


# ------------------------------------------
# CHAT INPUT
# ------------------------------------------

question = st.chat_input(
    "Ask something about your dataset..."
)


# ------------------------------------------
# AGENT EXECUTION
# ------------------------------------------

if question:

    st.session_state["agent_messages"].append(
        {
            "role": "user",
            "content": question
        }
    )

    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):

        with st.spinner("🤖 AI Agent is working..."):

            conversation_history = (
                st.session_state["agent_messages"][:-1]
            )

            try:

                agent_response = run_agent(
                    question,
                    df,
                    conversation_history,
                    numeric_method=numeric_method,
                    categorical_method=categorical_method,
                    remove_duplicate_rows=remove_duplicate_rows
                )

                tool_name = agent_response.get(
                    "tool",
                    "AI Agent"
                )

                result = agent_response.get(
                    "result",
                    "No result returned."
                )

                success = agent_response.get(
                    "success",
                    True
                )

                generated_sql = agent_response.get("sql")

                validation = agent_response.get("validation")

                cleaned_df = agent_response.get("cleaned_df")

                chart_info = None
                sql_result = None

                # RESULT
                st.markdown("### 📋 Agent Response")
                st.markdown(str(result))

                
                # TOOL NAME
                st.caption(
                    f"🔧 Tool Used: {tool_name}"
                )

                # EXECUTION STATUS
                if success:
                    st.success("Execution Status: Successful")
                else:
                    st.error("Execution Status: Partially Failed or Failed")

                # TASK EXECUTION VISUALIZATION
                if tool_name == "Multi-Step Agent":

                    executed_tasks = agent_response.get(
                        "executed_tasks", []
                    )

                    failed_tasks = agent_response.get(
                        "failed_tasks", []
                    )

                    task_labels = {
                        "data_analysis": "Data Analysis",
                        "chart": "Chart Generation",
                        "business_insights": "Business Insights",
                        "report": "Report Generation",
                        "cleaning": "Data Cleaning"
                    }

                    st.markdown("### 📊 Task Execution Dashboard")

                    total_tasks = len(executed_tasks) + len(failed_tasks)

                    successful_count = len(executed_tasks)
                    failed_count = len(failed_tasks)

                    col1, col2, col3 = st.columns(3)

                    col1.metric("Total Tasks", total_tasks)
                    col2.metric("Successful", successful_count)
                    col3.metric("Failed", failed_count)

                    st.markdown("#### Task Status")

                    for task in executed_tasks:

                        task_name = task_labels.get(
                            task,
                            task.replace("_", " ").title()
                        )

                        st.success(f"✅ {task_name} — Successful")

                    for failed_task in failed_tasks:

                        task = failed_task.get("task", "Unknown")
                        error = failed_task.get("error", "Unknown error")

                        task_name = task_labels.get(
                            task,
                            task.replace("_", " ").title()
                        )

                        st.error(f"❌ {task_name} — Failed")

                        with st.expander(
                            f"View {task_name} Error"
                        ):
                            st.code(error)

                    if total_tasks == 0:
                        st.info("No tasks were executed.")

                # SQL QUERY
                if generated_sql:

                    with st.expander(
                        "📝 Generated SQL",
                        expanded=True
                    ):

                        st.code(
                            generated_sql,
                            language="sql"
                        )

                    sql_result = result

                    display_sql_results(
                        sql_result,
                        "current"
                    )

                # CLEANING VALIDATION
                if validation:

                    display_validation(
                        validation,
                        "current"
                    )

                # CLEANED DATASET
                if isinstance(cleaned_df, pd.DataFrame):

                    display_cleaned_dataset(
                        cleaned_df,
                        "current"
                    )

                # CHART GENERATION
                intent = classify_user_intent(question)

                if intent == "chart":

                    try:

                        x_column, y_column = detect_columns(
                            df,
                            question
                        )

                        if x_column is not None:

                            chart_type = recommend_chart(
                                df,
                                x_column=x_column,
                                y_column=y_column
                            )

                            chart_info = {
                                "chart_type": chart_type,
                                "x_column": x_column,
                                "y_column": y_column
                            }

                            display_chart(
                                chart_info,
                                df,
                                "current"
                            )

                        else:

                            st.warning(
                                "Unable to identify suitable "
                                "columns for this chart."
                            )

                    except Exception as e:

                        st.error(
                            f"Chart generation error: {e}"
                        )

                # NEXT ACTION
                next_action = get_next_action(tool_name)

                st.info(
                    f"💡 Suggested Next Step: {next_action}"
                )

                # SAVE ASSISTANT MESSAGE
                st.session_state["agent_messages"].append(
                    {
                        "role": "assistant",
                        "content": str(result),
                        "tool": tool_name,
                        "success": success,
                        "chart": chart_info,
                        "sql": generated_sql,
                        "sql_result": sql_result,
                        "cleaned_df": (
                            cleaned_df.copy()
                            if isinstance(cleaned_df, pd.DataFrame)
                            else None
                        ),
                        "validation": validation,
                        "next_action": next_action
                    }
                )

            except Exception as e:

                error_message = str(e)

                st.error(
                    f"Agent execution failed: {error_message}"
                )

                st.session_state["agent_messages"].append(
                    {
                        "role": "assistant",
                        "content": error_message,
                        "tool": "AI Agent",
                        "success": False
                    }
                )
