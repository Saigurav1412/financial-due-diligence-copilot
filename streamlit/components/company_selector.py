import streamlit as st

from utils.session import (
    initialize_session,
    get_backend,
    set_company,
)

from app.utils.helpers import normalize_company_name


def load_company(backend, company):
    """
    Prepares the company's filing and makes it
    the current company.
    """

    with st.spinner(
        "Downloading SEC filing and preparing embeddings..."
    ):

        try:

            company = backend.load_company(company)

        except Exception as e:

            st.error(f"Error:\n\n{e}")

            return

    company["company_folder"] = normalize_company_name(
        company["company"]
    )

    set_company(company)

    st.session_state.company_matches = []

    st.rerun()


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
        placeholder="Name or ticker, such as Apple or AAPL",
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

        st.session_state.company_matches = []

        with st.spinner("Searching SEC database..."):

            try:

                matches = backend.search_companies(
                    company_name.strip()
                )

            except Exception as e:

                st.error(f"Error:\n\n{e}")

                return

        if len(matches) == 1:

            load_company(backend, matches[0])

            return

        st.session_state.company_matches = matches

    # ======================================================
    # CHOOSE BETWEEN SEVERAL MATCHES
    # ======================================================

    matches = st.session_state.company_matches

    if matches:

        selected = st.selectbox(
            f"{len(matches)} companies match. Choose one:",
            matches,
            format_func=lambda match: (
                f"{match['company']} ({match['ticker']})"
            ),
        )

        if st.button(
            "Load Selected Company",
            type="primary",
            use_container_width=True,
        ):

            load_company(backend, selected)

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