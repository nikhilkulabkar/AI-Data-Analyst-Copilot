   


import streamlit as st
import pandas as pd
import plotly.express as px

from utils.ai_analyst import ask_data_analyst
from utils.data_manager import (
    load_dataset,
    get_active_dataset,
    get_dataset_name
)

# -------------------- PAGE CONFIG --------------------
st.set_page_config(
    page_title="AI Data Analyst Copilot",
    page_icon="🤖",
    layout="wide"
)

# -------------------- CUSTOM CSS --------------------
st.markdown("""
<style>
.stApp {
    background-color: #0e1117;
}
[data-testid="stSidebar"] {
    background-color: #161b22;
}
.block-container {
    padding-top: 2rem;
}
div[data-testid="stMetric"] {
    background-color: #161b22;
    border: 1px solid #30363d;
    padding: 20px;
    border-radius: 12px;
}
</style>
""", unsafe_allow_html=True)

# -------------------- SIDEBAR --------------------
st.sidebar.title("🤖 Data Copilot")
st.sidebar.caption("AI-Powered Analytics")

page = st.sidebar.radio(
    "Navigation",
    ["Dashboard", "Data Explorer", "AI Analyst", "SQL Assistant", "Reports"]
)

# -------------------- MAIN HEADING --------------------
st.title("📊 AI Data Analyst Copilot")
st.caption("Explore data • Generate insights • Ask AI")

st.divider()

# -------------------- DATA UPLOAD --------------------
uploaded_file = st.file_uploader(
    "Upload CSV or Excel file",
    type=["csv", "xlsx", "xls"],
    key="main_app_upload"
)

if uploaded_file is not None:
    load_dataset(uploaded_file)

# Get shared dataset
df = get_active_dataset()

# -------------------- DATA DASHBOARD --------------------
if df is not None:


    st.success(f"Active Dataset: {get_dataset_name()}")


    # -------------------- INTERACTIVE FILTERS --------------------

    # -------------------- INTERACTIVE FILTERS --------------------
    st.divider()
    st.subheader("🔎 Interactive Dashboard Filters")

    filter_columns = [
        col for col in ["Region", "Category", "Product"]
        if col in df.columns
    ]

    if filter_columns:

        filter_options = {
            column: sorted(
                df[column].dropna().unique().tolist(),
                key=str
            )
            for column in filter_columns
        }

        # Reset Filters Button
        if st.button("🔄 Reset All Filters"):

            for column in filter_columns:
                st.session_state[
                    f"dashboard_filter_{column}"
                ] = filter_options[column]

        filter_layout = st.columns(len(filter_columns))

        filtered_df = df.copy()

        for i, column in enumerate(filter_columns):

            options = filter_options[column]

            with filter_layout[i]:

                selected_values = st.multiselect(
                    f"Select {column}",
                    options=options,
                    default=options,
                    key=f"dashboard_filter_{column}"
                )

            filtered_df = filtered_df[
                filtered_df[column].isin(selected_values)
            ]

        df = filtered_df

    else:
        st.info("No supported filter columns found in this dataset.")

    # -------------------- BASIC METRICS --------------------

    # -------------------- BUSINESS KPI CARDS --------------------
    st.divider()
    st.subheader("📊 Business Performance Overview")

    col1, col2, col3, col4 = st.columns(4)

    total_sales = (
        df["Sales"].sum()
        if "Sales" in df.columns else 0
    )

    total_profit = (
        df["Profit"].sum()
        if "Profit" in df.columns else 0
    )

    total_orders = (
        df["Order_ID"].nunique()
        if "Order_ID" in df.columns else len(df)
    )

    average_order_value = (
        total_sales / total_orders
        if total_orders > 0 else 0
    )

    with col1:
        st.metric("💰 Total Sales", f"₹{total_sales:,.2f}")

    with col2:
        st.metric("📈 Total Profit", f"₹{total_profit:,.2f}")

    with col3:
        st.metric("🛒 Total Orders", f"{total_orders:,}")

    with col4:
        st.metric("📦 Average Order Value", f"₹{average_order_value:,.2f}")

    # -------------------- DATA PREVIEW --------------------
    st.subheader("Dataset Preview")

    st.dataframe(
        df.head(10),
        use_container_width=True
    )

    st.divider()

    # -------------------- AUTOMATIC PROFILING --------------------
    st.subheader("🔍 Automatic Data Profiling")

    tab1, tab2, tab3, tab4 = st.tabs(
        ["Data Types", "Missing Values", "Statistics", "Unique Values"]
    )

    with tab1:

        dtype_df = pd.DataFrame({
            "Column": df.columns,
            "Data Type": df.dtypes.astype(str).values
        })

        st.dataframe(dtype_df, use_container_width=True)

    with tab2:

        missing_df = pd.DataFrame({
            "Column": df.columns,
            "Missing Count": df.isnull().sum().values,
            "Missing Percentage": (
                df.isnull().mean().values * 100
            ).round(2)
        })

        st.dataframe(missing_df, use_container_width=True)

    with tab3:

        numeric_df = df.select_dtypes(include="number")

        if not numeric_df.empty:

            st.dataframe(
                numeric_df.describe().round(2),
                use_container_width=True
            )

        else:

            st.info("No numerical columns found.")

    with tab4:

        unique_df = pd.DataFrame({
            "Column": df.columns,
            "Unique Values": df.nunique().values
        })

        st.dataframe(unique_df, use_container_width=True)

    # -------------------- DATA QUALITY --------------------
    st.divider()

    st.subheader("🛡️ Data Quality Summary")

    quality_col1, quality_col2 = st.columns(2)

    with quality_col1:

        st.write("### Duplicate Records")

        duplicate_rows = int(df.duplicated().sum())
        if duplicate_rows == 0:
            st.success("No duplicate rows found.")
        else:
            st.warning(f"{duplicate_rows} duplicate rows found.")

    with quality_col2:

        st.write("### Missing Data")

        missing_values = int(df.isnull().sum().sum())
        if missing_values == 0:
            st.success("No missing values found.")
        else:
            st.warning(f"{missing_values} missing values found.")

    # -------------------- VISUALIZATION --------------------
    
    st.divider()

    st.subheader("📈 Interactive Data Visualization")

    chart_type = st.selectbox(
        "Select Chart Type",
        [
            "Bar Chart",
            "Pie Chart",
            "Line Chart",
            "Scatter Plot",
            "Histogram",
            "Sales vs Profit Comparison"
        ]
    )

    numeric_columns = df.select_dtypes(
        include="number"
    ).columns.tolist()

    all_columns = df.columns.tolist()

    # -------------------- BAR CHART --------------------
    fig = None
    if chart_type == "Bar Chart":

        if numeric_columns and all_columns:

            x_column = st.selectbox(
                "Select Category Column",
                all_columns,
                key="bar_x"
            )

            y_column = st.selectbox(
                "Select Numeric Column",
                numeric_columns,
                key="bar_y"
            )

            chart_data = (
                df.groupby(x_column)[y_column]
                .sum()
                .reset_index()
                .sort_values(y_column, ascending=False)
            )

            fig = px.bar(
                chart_data,
                x=x_column,
                y=y_column,
                title=f"{y_column} by {x_column}"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        else:

            st.warning("Numeric columns are required.")

    # -------------------- PIE CHART --------------------
    elif chart_type == "Pie Chart":

        if numeric_columns and all_columns:

            category_column = st.selectbox(
                "Select Category Column",
                all_columns,
                key="pie_category"
            )

            value_column = st.selectbox(
                "Select Numeric Column",
                numeric_columns,
                key="pie_value"
            )

            pie_data = (
                df.groupby(category_column)[value_column]
                .sum()
                .reset_index()
                .sort_values(value_column, ascending=False)
            )

            fig = px.pie(
                pie_data,
                names=category_column,
                values=value_column,
                title=f"{value_column} Distribution by {category_column}",
                hole=0.35
            )

            fig.update_traces(
                textinfo="label+percent"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        else:

            st.warning("Numeric columns are required.")

    # -------------------- LINE CHART --------------------
    
    elif chart_type == "Line Chart":

        if numeric_columns and all_columns:

            x_column = st.selectbox(
                "Select X Column",
                all_columns,
                key="line_x"
            )

            y_column = st.selectbox(
                "Select Numeric Column",
                numeric_columns,
                key="line_y"
            )

            line_data = df.copy()

            # Convert date column into datetime
            if "date" in x_column.lower():
                line_data[x_column] = pd.to_datetime(
                    line_data[x_column],
                    errors="coerce"
                )

            line_data = (
                line_data.groupby(x_column, dropna=False)[y_column]
                .sum()
                .reset_index()
                .sort_values(x_column)
            )

            fig = px.line(
                line_data,
                x=x_column,
                y=y_column,
                markers=True,
                title=f"{y_column} Trend by {x_column}"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        else:
            st.warning("Numeric columns are required.")

    # -------------------- SCATTER PLOT --------------------
    elif chart_type == "Scatter Plot":

        if len(numeric_columns) >= 2:

            x_column = st.selectbox(
                "Select X Axis",
                numeric_columns,
                key="scatter_x"
            )

            y_column = st.selectbox(
                "Select Y Axis",
                numeric_columns,
                key="scatter_y"
            )

            fig = px.scatter(
                df,
                x=x_column,
                y=y_column,
                title=f"{x_column} vs {y_column}"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        else:

            st.warning(
                "At least two numeric columns are required."
            )

    # -------------------- HISTOGRAM --------------------
    elif chart_type == "Histogram":

        if numeric_columns:

            column = st.selectbox(
                "Select Numeric Column",
                numeric_columns,
                key="hist_column"
            )

            fig = px.histogram(
                df,
                x=column,
                title=f"Distribution of {column}"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        else:

            st.warning("Numeric columns are required.")

    # -------------------- SALES VS PROFIT COMPARISON --------------------
    elif chart_type == "Sales vs Profit Comparison":

        if all(col in df.columns for col in ["Sales", "Profit"]):

            category_column = st.selectbox(
                "Select Comparison Category",
                df.select_dtypes(
                    exclude="number"
                ).columns.tolist(),
                key="sales_profit_category"
            )

            comparison_data = (
                df.groupby(category_column)[["Sales", "Profit"]]
                .sum()
                .reset_index()
            )

            comparison_data = comparison_data.sort_values(
                "Sales",
                ascending=False
            )

            fig = px.bar(
                comparison_data,
                x=category_column,
                y=["Sales", "Profit"],
                barmode="group",
                title=f"Sales vs Profit by {category_column}",
                labels={
                    "value": "Amount",
                    "variable": "Metric"
                }
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        else:
            st.warning(
                "Dataset must contain Sales and Profit columns."
            )
    # -------------------- CHART DOWNLOAD --------------------
    if fig is not None:

        chart_html = fig.to_html(
            full_html=True,
            include_plotlyjs=True
        )

        st.download_button(
            label="📥 Download Chart as HTML",
            data=chart_html,
            file_name="data_visualization.html",
            mime="text/html",
            key="download_chart_html"
        )

        try:
            chart_png = fig.to_image(
                format="png",
                width=1200,
                height=700,
                scale=2
            )

            st.download_button(
                label="📷 Download Chart as PNG",
                data=chart_png,
                file_name="data_visualization.png",
                mime="image/png",
                key="download_chart_png"
            )

        except Exception as e:
            st.warning(f"PNG export unavailable: {e}")

    # -------------------- AI ANALYST CHAT --------------------
    if page == "AI Analyst":

        st.divider()

        st.subheader("🤖 AI Data Analyst")
        st.caption("Ask questions about your active dataset.")

        if "ai_chat_messages" not in st.session_state:
            st.session_state.ai_chat_messages = []

        if st.button("🗑️ Clear Chat"):

            st.session_state.ai_chat_messages = []
            st.rerun()

        # Display previous messages
        for message in st.session_state.ai_chat_messages:

            with st.chat_message(message["role"]):
                st.markdown(message["content"])

        # Chat input
        question = st.chat_input(
            "Ask a question about your dataset..."
        )

        if question:

            st.session_state.ai_chat_messages.append({
                "role": "user",
                "content": question
            })

            with st.chat_message("user"):
                st.markdown(question)

            with st.chat_message("assistant"):

                with st.spinner(
                    "AI is analyzing your dataset..."
                ):

                    answer = ask_data_analyst(
                        question,
                        df
                    )

                    st.markdown(answer)

            st.session_state.ai_chat_messages.append({
                "role": "assistant",
                "content": answer
            })

            st.rerun()

# -------------------- EMPTY DASHBOARD --------------------
else:

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Rows", "—")
    col2.metric("Total Columns", "—")
    col3.metric("Missing Values", "—")
    col4.metric("Duplicate Rows", "—")

    st.info(
        "Upload a CSV or Excel file to begin your analysis."
    )

    st.subheader("Welcome to your AI Data Workspace")

    left_col, right_col = st.columns(2)

    with left_col:

        st.markdown("### 📁 Data Explorer")

        st.write(
            "Upload and explore CSV or Excel datasets."
        )

    with right_col:

        st.markdown("### 🤖 AI Analyst")

        st.write(
            "Ask questions and discover business insights."
        )

    if page == "AI Analyst":

        st.warning(
            "Please upload a dataset first to use AI Analyst."
        )

# -------------------- FOOTER --------------------
st.divider()

st.caption(
    "AI Data Analyst Copilot | Built with Python & Streamlit"
)
