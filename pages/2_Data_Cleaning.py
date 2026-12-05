

import streamlit as st
import pandas as pd

from utils.data_manager import (
    get_active_dataset,
    get_dataset_name
)

from utils.data_cleaner import (
    get_cleaning_report,
    clean_dataset
)

st.set_page_config(
    page_title="Smart Data Cleaning",
    page_icon="🧹",
    layout="wide"
)

st.title("🧹 Smart Data Cleaning")
st.caption("Clean and prepare your dataset for analysis.")

df = get_active_dataset()

if df is None:

    st.warning(
        "No shared dataset found. Please upload a dataset "
        "from the Home page first."
    )

else:

    st.success(f"Active Dataset: {get_dataset_name()}")

    st.subheader("📋 Original Dataset")

    st.dataframe(
        df.head(100),
        use_container_width=True
    )

    report = get_cleaning_report(df)

    st.subheader("🔎 Data Quality Report")

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "Duplicate Rows",
        report["duplicate_rows"]
    )

    c2.metric(
        "Missing Cells",
        report["total_missing_cells"]
    )

    c3.metric(
        "Columns With Missing Values",
        len(report["columns_with_missing"])
    )

    with st.expander("Missing Values By Column"):

        st.dataframe(
            pd.DataFrame.from_dict(
                report["missing_by_column"],
                orient="index",
                columns=["Missing Values"]
            ),
            use_container_width=True
        )

    st.divider()

    st.subheader("⚙️ Cleaning Options")

    remove_duplicates_option = st.checkbox(
        "Remove duplicate rows",
        value=True
    )

    numeric_method = st.selectbox(
        "Fill missing numeric values",
        ["mean", "median", "zero"]
    )

    categorical_method = st.selectbox(
        "Fill missing categorical values",
        ["mode", "unknown"]
    )

    if st.button("🧹 Clean Dataset", type="primary"):

        cleaned_df = clean_dataset(
            df,
            remove_duplicate_rows=remove_duplicates_option,
            numeric_method=numeric_method,
            categorical_method=categorical_method
        )

        st.session_state["cleaned_df"] = cleaned_df

    if "cleaned_df" in st.session_state:

        cleaned_df = st.session_state["cleaned_df"]

        st.divider()

        st.subheader("✨ Cleaned Dataset Preview")

        st.dataframe(
            cleaned_df.head(100),
            use_container_width=True
        )

        c1, c2, c3 = st.columns(3)

        c1.metric(
            "Cleaned Rows",
            f"{len(cleaned_df):,}"
        )

        c2.metric(
            "Remaining Missing Values",
            int(cleaned_df.isnull().sum().sum())
        )

        c3.metric(
            "Remaining Duplicates",
            int(cleaned_df.duplicated().sum())
        )

        st.download_button(
            "⬇️ Download Cleaned CSV",
            data=cleaned_df.to_csv(index=False).encode("utf-8"),
            file_name="cleaned_dataset.csv",
            mime="text/csv"
        )

        if st.button("🔄 Replace Shared Dataset With Cleaned Data"):

            st.session_state["shared_df"] = cleaned_df.copy()

            st.session_state.pop("cleaned_df", None)

            st.success(
                "Shared dataset has been updated with cleaned data!"
            )

            st.rerun()

        st.info(
            "Cleaning is applied to a preview first. "
            "The shared dataset changes only when you click "
            "'Replace Shared Dataset With Cleaned Data'."
        )
