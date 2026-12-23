import streamlit as st

from utils.session import (
    initialize_session,
    get_backend,
    set_company,
)

from app.utils.helpers import normalize_company_name


def company_selector():
    """
    Company selection component.
    """

    initialize_session()

    backend = get_backend()

    # ======================================================
    # HEADER
    # ======================================================

    st.subheader("🏢 Company Selection")

    st.caption(
        """
Search for a publicly traded company to download,
parse and index its latest SEC filing.
"""
    )

    # ======================================================
    # SUGGESTED COMPANIES
    # ======================================================

    with st.expander("💡 Popular Companies", expanded=False):

        st.markdown(
            """
• Apple

• Microsoft

• NVIDIA

• Amazon

• Tesla

• Alphabet

• Meta

• Netflix
"""
        )

    # ======================================================
    # INPUT
    # ======================================================

    company_name = st.text_input(
        "Company Name",
        placeholder="Example: Apple, Microsoft, NVIDIA...",
    )

    load = st.button(
        "🚀 Load Company",
        type="primary",
        use_container_width=True,
    )

    if load:

        if not company_name.strip():

            st.warning(
                "Please enter a company name."
            )

            return

        with st.spinner(
            "Downloading SEC filing and preparing embeddings..."
        ):

            try:

                company = backend.load_company(
                    company_name.strip()
                )

                company["company_folder"] = (
                    normalize_company_name(
                        company["company"]
                    )
                )

                set_company(company)

                st.rerun()

            except Exception as e:

                st.error(f"Error:\n\n{e}")

                return
    
        # ======================================================
    # CURRENT COMPANY
    # ======================================================

    if not st.session_state.company_loaded:

        st.info(
            """
No company has been loaded.

Load a company to begin:

• SEC Filing Download

• Financial Question Answering

• Due Diligence Report Generation

• Retrieval-Augmented Search
"""
        )

        return

    company = st.session_state.company

    st.divider()

    st.subheader("📄 Current Company")

    left, right = st.columns([3, 2])

    with left:

        st.metric(
            "Company",
            company["company"]
        )

        st.metric(
            "Ticker",
            company["ticker"]
        )

    with right:

        st.metric(
            "CIK",
            company["cik"]
        )

        st.metric(
            "Status",
            "Ready"
        )

    st.success(
        f"""
✅ **{company['company']}** is ready for analysis.

The latest SEC filing has been downloaded,
parsed, chunked, embedded and indexed into ChromaDB.
"""
    )

    st.caption(
        "You can now use the AI Chat or generate a Financial Due Diligence Report."
    )