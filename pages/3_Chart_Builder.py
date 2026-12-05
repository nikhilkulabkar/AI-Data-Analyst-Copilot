


import streamlit as st
import pandas as pd

from utils.data_manager import (
    get_active_dataset,
    get_dataset_name
)

from tools.chart_tools import (
    create_chart,
    recommend_chart
)

st.set_page_config(
    page_title="Chart Builder",
    page_icon="📈",
    layout="wide"
)

st.title("📈 Interactive Chart Builder")
st.caption("Create visualizations from your shared dataset.")

df = get_active_dataset()

if df is None:

    st.warning(
        "No shared dataset available. Upload your dataset "
        "from the Home page first."
    )

else:

    st.success(f"Active Dataset: {get_dataset_name()}")

    st.subheader("Dataset Preview")

    st.dataframe(
        df.head(50),
        use_container_width=True
    )

    st.divider()

    st.subheader("⚙️ Chart Configuration")

    columns = df.columns.tolist()

    numeric_columns = df.select_dtypes(
        include="number"
    ).columns.tolist()

    chart_type = st.selectbox(
        "Select Chart Type",
        ["Bar", "Line", "Scatter", "Histogram", "Box"]
    )

    x_column = st.selectbox(
        "Select X Column",
        columns
    )

    y_column = None

    if chart_type in ["Bar", "Line", "Scatter", "Box"]:

        if numeric_columns:

            y_column = st.selectbox(
                "Select Y Column",
                numeric_columns
            )

        else:

            st.warning(
                "This chart requires numeric columns."
            )

    if st.button("📊 Generate Chart", type="primary"):

        try:

            fig = create_chart(
                df,
                chart_type.lower(),
                x_column,
                y_column
            )

            st.session_state["generated_chart"] = fig

        except Exception as e:

            st.error(f"Chart generation error: {e}")

    if "generated_chart" in st.session_state:

        st.divider()

        st.subheader("📊 Generated Visualization")

        st.plotly_chart(
            st.session_state["generated_chart"],
            use_container_width=True
        )

        chart_html = st.session_state[
            "generated_chart"
        ].to_html()

        st.download_button(
            "⬇️ Download Chart HTML",
            data=chart_html,
            file_name="interactive_chart.html",
            mime="text/html"
        )

    st.divider()

    st.subheader("💡 Chart Recommendation")

    recommended = recommend_chart(
        df,
        x_column=x_column,
        y_column=y_column
    )

    st.info(
        f"Recommended chart type: **{recommended.title()}**"
    )
