

import streamlit as st

from utils.data_manager import (
    get_active_dataset,
    get_dataset_name
)

from utils.report_generator import (
    generate_data_report,
    generate_pdf_report
)

st.set_page_config(
    page_title="Report Generator",
    page_icon="📄",
    layout="wide"
)

st.title("📄 Automated Data Report Generator")

st.caption(
    "Generate downloadable dataset analysis reports."
)

df = get_active_dataset()

if df is None:

    st.warning(
        "No dataset available. Upload a dataset from the Home page first."
    )

else:

    st.success(
        f"Active Dataset: {get_dataset_name()}"
    )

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
        "📄 Generate Report",
        type="primary"
    ):

        with st.spinner("Generating reports..."):

            try:

                # MARKDOWN REPORT
                report = generate_data_report(df)

                # PDF REPORT
                pdf_report = generate_pdf_report(df)

                # SAVE IN SESSION
                st.session_state["generated_data_report"] = report

                st.session_state["generated_pdf_report"] = pdf_report

                st.success(
                    "Reports generated successfully!"
                )

            except Exception as e:

                st.error(
                    f"Report generation error: {e}"
                )

    # DISPLAY GENERATED REPORTS
    if "generated_data_report" in st.session_state:

        report = st.session_state["generated_data_report"]

        st.subheader("📄 Generated Report")

        st.markdown(report)

        st.divider()

        st.subheader("⬇️ Download Reports")

        col1, col2, col3 = st.columns(3)

        with col1:

            st.download_button(
                "📄 Download Markdown",
                data=report,
                file_name="data_analysis_report.md",
                mime="text/markdown",
                use_container_width=True
            )

        with col2:

            st.download_button(
                "📝 Download Text",
                data=report,
                file_name="data_analysis_report.txt",
                mime="text/plain",
                use_container_width=True
            )

        with col3:

            if "generated_pdf_report" in st.session_state:

                st.download_button(
                    "📕 Download PDF",
                    data=st.session_state["generated_pdf_report"],
                    file_name="AI_Data_Analyst_Report.pdf",
                    mime="application/pdf",
                    use_container_width=True
                )
