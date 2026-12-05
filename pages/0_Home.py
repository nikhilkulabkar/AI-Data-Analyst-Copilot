
import streamlit as st
import pandas as pd

from utils.data_manager import (
    load_dataset,
    get_active_dataset,
    get_dataset_name,
    clear_dataset
)

st.set_page_config(
    page_title="AI Data Analyst Copilot",
    page_icon="🤖",
    layout="wide"
)

# Custom UI
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #0e1117, #161b26);
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}

div[data-testid="stMetric"] {
    background: rgba(255,255,255,0.04);
    border: 1px solid rgba(255,255,255,0.08);
    padding: 20px;
    border-radius: 15px;
}

div[data-testid="stMetricValue"] {
    font-size: 28px;
}

div[data-testid="stFileUploader"] {
    border-radius: 12px;
}

</style>
""", unsafe_allow_html=True)

# Header
st.title("🤖 AI Data Analyst Copilot")

st.markdown(
    "### Your intelligent workspace for data analysis"
)

st.caption(
    "Upload data, explore trends, generate insights "
    "and build reports in one place."
)

st.divider()

# Upload shared dataset
st.subheader("📂 Your Workspace")

uploaded_file = st.file_uploader(
    "Upload a CSV or Excel dataset",
    type=["csv", "xlsx", "xls"],
    key="home_upload"
)

if uploaded_file is not None:
    load_dataset(uploaded_file)

df = get_active_dataset()

if df is not None:

    st.success(f"Active Dataset: {get_dataset_name()}")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Rows", f"{len(df):,}")
    col2.metric("Total Columns", len(df.columns))
    col3.metric(
        "Missing Values",
        f"{int(df.isnull().sum().sum()):,}"
    )
    col4.metric(
        "Duplicate Rows",
        f"{int(df.duplicated().sum()):,}"
    )

    st.divider()

    st.subheader("📋 Dataset Preview")

    st.dataframe(
        df.head(10),
        use_container_width=True
    )

    st.subheader("📊 Numeric Overview")

    numeric_df = df.select_dtypes(include="number")

    if not numeric_df.empty:

        st.dataframe(
            numeric_df.describe().round(2),
            use_container_width=True
        )

    else:

        st.info("No numeric columns found.")

    if st.button("🗑️ Remove Active Dataset"):

        clear_dataset()
        st.rerun()

else:

    st.info(
        "Upload your dataset above to activate your workspace."
    )

st.divider()

# Feature overview
st.subheader("🚀 Copilot Tools")

col1, col2, col3 = st.columns(3)

with col1:

    st.markdown("### 📊")

    st.markdown("**Interactive Dashboard**")

    st.caption(
        "Explore your dataset with filters, "
        "KPIs and interactive charts."
    )

with col2:

    st.markdown("### 🧠")

    st.markdown("**AI Data Analyst**")

    st.caption(
        "Ask questions about your data "
        "and get analytical explanations."
    )

with col3:

    st.markdown("### 🧹")

    st.markdown("**Smart Data Cleaning**")

    st.caption(
        "Detect duplicates and handle missing values."
    )

col1, col2, col3 = st.columns(3)

with col1:

    st.markdown("### 📈")

    st.markdown("**Chart Builder**")

    st.caption(
        "Build charts and visualize your data."
    )

with col2:

    st.markdown("### 💡")

    st.markdown("**Business Insights**")

    st.caption(
        "Discover trends and business recommendations."
    )

with col3:

    st.markdown("### 📝")

    st.markdown("**SQL & Reports**")

    st.caption(
        "Generate SQL queries and downloadable reports."
    )

st.divider()

st.caption(
    "AI Data Analyst Copilot | Built with Python, "
    "Streamlit, Pandas and Gemini"
)
