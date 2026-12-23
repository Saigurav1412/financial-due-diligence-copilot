import streamlit as st

from utils.session import (
    get_backend,
    get_company,
    get_report,
    set_report,
)


def report_viewer():
    """
    Displays the Financial Due Diligence Report.
    """

    backend = get_backend()
    company = get_company()

    # ======================================================
    # HEADER
    # ======================================================

    st.markdown("### 📄 AI Financial Due Diligence Report")

    st.caption(
        f"""
Generate a comprehensive AI-powered due diligence report
for **{company['company']}** using the latest SEC filing.
"""
    )

    st.divider()

    # ======================================================
    # REPORT FEATURES
    # ======================================================

    with st.expander("📋 Report Contents", expanded=False):

        st.markdown(
            """
The generated report typically includes:

- Executive Summary
- Business Overview
- Financial Performance
- Revenue Analysis
- Risk Factors
- Management Discussion
- Competitive Landscape
- Investment Insights
"""
        )

    # ======================================================
    # REPORT GENERATION
    # ======================================================

    generate = st.button(
        "🚀 Generate Due Diligence Report",
        type="primary",
        use_container_width=True,
    )

    if generate:

        with st.spinner("Analyzing SEC filing and generating report..."):

            try:

                report = backend.generate_report(
                    company_name=company["company_folder"]
                )

                set_report(report)

                st.rerun()

            except Exception as e:

                st.error(f"Error generating report:\n\n{e}")

                return

    report = get_report()

    # ======================================================
    # EMPTY STATE
    # ======================================================

    if report is None:

        st.info(
            """
No report has been generated yet.

Click **Generate Due Diligence Report**
to create an AI-powered financial report
based on the selected SEC filing.
"""
        )

        return

    st.divider()

        # ======================================================
    # REPORT
    # ======================================================

    st.subheader("📑 Generated Report")

    st.markdown(report["answer"])

    # ======================================================
    # SOURCE CITATIONS
    # ======================================================

    if report.get("sources"):

        st.divider()

        with st.expander(
            f"📚 Source Citations ({len(report['sources'])})",
            expanded=False,
        ):

            for idx, source in enumerate(report["sources"], start=1):

                if "section" in source:

                    st.markdown(
                        f"**{idx}.** {source['section']}"
                    )

                else:

                    st.markdown(
                        f"**{idx}.** Chunk {source['chunk_number']}"
                    )

    # ======================================================
    # DOWNLOAD OPTIONS
    # ======================================================

    st.divider()

    st.subheader("⬇ Export Report")

    col1, col2 = st.columns(2)

    with col1:

        st.download_button(
            label="⬇ Download Markdown",
            data=report["answer"],
            file_name=f"{company['company_folder']}_due_diligence.md",
            mime="text/markdown",
            use_container_width=True,
        )

    with col2:

        st.download_button(
            label="⬇ Download Text",
            data=report["answer"],
            file_name=f"{company['company_folder']}_due_diligence.txt",
            mime="text/plain",
            use_container_width=True,
        )

    # ======================================================
    # REPORT SUMMARY
    # ======================================================

    st.divider()

    stat1, stat2, stat3 = st.columns(3)

    with stat1:

        st.metric(
            "Report Status",
            "Generated",
        )

    with stat2:

        st.metric(
            "Sources Used",
            len(report.get("sources", [])),
        )

    with stat3:

        st.metric(
            "Company",
            company["ticker"],
        )

    st.caption(
        "This report is AI-generated from the latest SEC filing and should be reviewed alongside the original filing for critical financial decisions."
    )