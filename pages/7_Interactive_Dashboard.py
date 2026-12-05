


import streamlit as st
import pandas as pd
import plotly.express as px

from utils.data_manager import (
    load_dataset,
    get_active_dataset,
    get_dataset_name,
    clear_dataset
)

st.set_page_config(
    page_title="Interactive Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Interactive Data Dashboard")
st.caption("Your data workspace — explore, analyze and visualize.")

# Dataset uploader
uploaded_file = st.file_uploader(
    "Upload CSV or Excel dataset",
    type=["csv", "xlsx", "xls"],
    key="dashboard_upload"
)

if uploaded_file is not None:
    load_dataset(uploaded_file)

df = get_active_dataset()

# Dataset status
if df is not None:

    st.success(f"Active Dataset: {get_dataset_name()}")

    if st.button("🗑️ Remove Dataset"):
        clear_dataset()
        st.rerun()

    # Sidebar filters
    st.sidebar.header("🔎 Dashboard Filters")

    filtered_df = df.copy()

    categorical_columns = list(
        filtered_df.select_dtypes(
            include=["object", "category", "string", "bool"]
        ).columns
    )

    for column in categorical_columns:

        unique_values = filtered_df[column].dropna().unique()

        if 0 < len(unique_values) <= 100:

            selected_values = st.sidebar.multiselect(
                f"Filter {column}",
                options=list(unique_values),
                default=list(unique_values),
                key=f"filter_{column}"
            )

            filtered_df = filtered_df[
                filtered_df[column].isin(selected_values)
                | filtered_df[column].isna()
            ]

    numeric_columns = list(
        filtered_df.select_dtypes(include="number").columns
    )

    for column in numeric_columns:

        if filtered_df[column].dropna().empty:
            continue

        min_value = float(filtered_df[column].min())
        max_value = float(filtered_df[column].max())

        if min_value < max_value:

            selected_range = st.sidebar.slider(
                f"Range: {column}",
                min_value=min_value,
                max_value=max_value,
                value=(min_value, max_value),
                key=f"range_{column}"
            )

            filtered_df = filtered_df[
                filtered_df[column].between(
                    selected_range[0],
                    selected_range[1]
                )
                | filtered_df[column].isna()
            ]

    # KPIs
    st.subheader("📈 Key Metrics")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Records", f"{len(filtered_df):,}")
    c2.metric("Columns", len(filtered_df.columns))
    c3.metric(
        "Missing Cells",
        f"{int(filtered_df.isnull().sum().sum()):,}"
    )
    c4.metric(
        "Duplicate Rows",
        f"{int(filtered_df.duplicated().sum()):,}"
    )

    st.divider()

    # Charts
    st.subheader("📊 Visual Analytics")

    if not filtered_df.empty:

        chart_col1, chart_col2 = st.columns(2)

        with chart_col1:

            chart_type = st.selectbox(
                "Chart Type",
                [
                    "Bar Chart",
                    "Line Chart",
                    "Scatter Plot",
                    "Histogram",
                    "Box Plot",
                    "Pie Chart"
                ]
            )

        with chart_col2:

            x_column = st.selectbox(
                "Select X Column",
                filtered_df.columns,
                key="dashboard_x"
            )

        y_column = None

        if chart_type in [
            "Bar Chart",
            "Line Chart",
            "Scatter Plot",
            "Box Plot"
        ]:

            if numeric_columns:

                y_column = st.selectbox(
                    "Select Y Column",
                    numeric_columns,
                    key="dashboard_y"
                )

        if chart_type == "Bar Chart" and y_column:

            chart_df = (
                filtered_df.groupby(
                    x_column,
                    dropna=False
                )[y_column]
                .sum()
                .reset_index()
            )

            fig = px.bar(
                chart_df,
                x=x_column,
                y=y_column,
                title=f"{y_column} by {x_column}"
            )

            st.plotly_chart(fig, use_container_width=True)

        elif chart_type == "Line Chart" and y_column:

            chart_df = (
                filtered_df.groupby(
                    x_column,
                    dropna=False
                )[y_column]
                .sum()
                .reset_index()
            )

            fig = px.line(
                chart_df,
                x=x_column,
                y=y_column,
                markers=True,
                title=f"{y_column} Trend"
            )

            st.plotly_chart(fig, use_container_width=True)

        elif chart_type == "Scatter Plot" and y_column:

            fig = px.scatter(
                filtered_df,
                x=x_column,
                y=y_column,
                title=f"{x_column} vs {y_column}"
            )

            st.plotly_chart(fig, use_container_width=True)

        elif chart_type == "Histogram":

            fig = px.histogram(
                filtered_df,
                x=x_column,
                title=f"Distribution of {x_column}"
            )

            st.plotly_chart(fig, use_container_width=True)

        elif chart_type == "Box Plot" and y_column:

            fig = px.box(
                filtered_df,
                x=x_column,
                y=y_column,
                title=f"{y_column} by {x_column}"
            )

            st.plotly_chart(fig, use_container_width=True)

        elif chart_type == "Pie Chart":

            pie_df = (
                filtered_df[x_column]
                .value_counts(dropna=False)
                .reset_index()
            )

            pie_df.columns = [x_column, "Count"]

            fig = px.pie(
                pie_df,
                names=x_column,
                values="Count",
                title=f"Distribution of {x_column}"
            )

            st.plotly_chart(fig, use_container_width=True)

    else:

        st.warning("No data available for selected filters.")

    # Dataset view
    st.divider()

    st.subheader("📋 Dataset")

    st.dataframe(
        filtered_df,
        use_container_width=True,
        height=400
    )

    st.download_button(
        "⬇️ Download Filtered Dataset",
        data=filtered_df.to_csv(index=False).encode("utf-8"),
        file_name="filtered_dataset.csv",
        mime="text/csv"
    )

    # Data quality
    with st.expander("🧹 Data Quality Details"):

        st.dataframe(
            filtered_df.isnull().sum().to_frame(
                "Missing Values"
            ),
            use_container_width=True
        )

        st.dataframe(
            filtered_df.dtypes.astype(str).to_frame(
                "Data Type"
            ),
            use_container_width=True
        )

else:

    st.info(
        "Upload your dataset above to start exploring."
    )

    st.markdown("""
    ### What you can do here:

    - 📈 View key performance metrics
    - 🔎 Filter your data
    - 📊 Create interactive charts
    - 📋 Explore records
    - 🧹 Check data quality
    - ⬇️ Download filtered data
    """)
