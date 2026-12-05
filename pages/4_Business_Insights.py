
# import streamlit as st
# import pandas as pd

# from utils.business_insights import generate_business_insights

# st.set_page_config(
#     page_title="AI Business Insights",
#     page_icon="💡",
#     layout="wide"
# )

# st.title("💡 AI Business Insights")
# st.caption("Generate business findings and actionable recommendations using AI.")

# uploaded_file = st.file_uploader(
#     "Upload CSV or Excel dataset",
#     type=["csv", "xlsx", "xls"]
# )

# if uploaded_file is not None:

#     try:

#         if uploaded_file.name.endswith(".csv"):
#             df = pd.read_csv(uploaded_file)
#         else:
#             df = pd.read_excel(uploaded_file)

#         st.success("Dataset loaded successfully!")

#         st.subheader("Dataset Preview")

#         st.dataframe(
#             df.head(100),
#             use_container_width=True
#         )

#         st.write(
#             f"**Rows:** {df.shape[0]} | "
#             f"**Columns:** {df.shape[1]}"
#         )

#         st.divider()

#         if st.button(
#             "✨ Generate Business Insights",
#             type="primary"
#         ):

#             with st.spinner(
#                 "AI is analyzing your dataset... Please wait."
#             ):

#                 insights = generate_business_insights(df)

#                 st.session_state.business_insights_result = insights

#         if "business_insights_result" in st.session_state:

#             st.subheader("AI Business Analysis")

#             st.markdown(
#                 st.session_state.business_insights_result
#             )

#             st.download_button(
#                 "⬇️ Download Insights Report",
#                 data=st.session_state.business_insights_result,
#                 file_name="business_insights_report.md",
#                 mime="text/markdown"
#             )

#     except Exception as e:

#         st.error(f"Error: {e}")

# else:

#     st.info("Upload a dataset to generate business insights.")




import streamlit as st

from utils.data_manager import (
    get_active_dataset,
    get_dataset_name
)

from utils.business_insights import generate_business_insights

st.set_page_config(
    page_title="AI Business Insights",
    page_icon="💡",
    layout="wide"
)

st.title("💡 AI Business Insights")
st.caption("Generate business findings and actionable recommendations using AI.")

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

    st.write(
        f"**Rows:** {df.shape[0]} | "
        f"**Columns:** {df.shape[1]}"
    )

    st.divider()

    if st.button(
        "✨ Generate Business Insights",
        type="primary"
    ):

        with st.spinner(
            "AI is analyzing your dataset... Please wait."
        ):

            try:

                insights = generate_business_insights(df)

                st.session_state["business_insights_result"] = insights

            except Exception as e:

                st.error(f"Insights generation error: {e}")

    if "business_insights_result" in st.session_state:

        st.subheader("💡 AI Business Analysis")

        st.markdown(
            st.session_state["business_insights_result"]
        )

        st.download_button(
            "⬇️ Download Insights Report",
            data=st.session_state["business_insights_result"],
            file_name="business_insights_report.md",
            mime="text/markdown"
        )

