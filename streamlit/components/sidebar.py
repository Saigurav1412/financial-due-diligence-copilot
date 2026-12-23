import streamlit as st


def render_sidebar():

    with st.sidebar:

        st.title("💼 FDD Copilot")

        st.markdown("---")

        st.markdown(
            """
### Navigation

🏠 Home

💬 Chat

📄 Due Diligence Report

⚙️ Settings
"""
        )

        st.markdown("---")

        st.success("Backend Connected")

        st.markdown("---")

        st.caption(
            "Built using Streamlit, Gemini, ChromaDB and SEC EDGAR."
        )