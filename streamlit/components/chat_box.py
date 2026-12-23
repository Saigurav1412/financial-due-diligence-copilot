import streamlit as st

from utils.session import (
    get_backend,
    get_company,
    add_chat_message,
    get_chat_history,
)

from components.source_viewer import source_viewer


def chat_box():
    """
    Displays the Financial AI chat interface.
    """

    backend = get_backend()
    company = get_company()

    st.markdown("### 💬 Ask Financial Questions")

    st.caption(
        f"Ask questions about **{company['company']}** based on the latest SEC filing."
    )

    st.divider()

    # -------------------------------------------------------
    # Suggested Questions
    # -------------------------------------------------------

    with st.expander("💡 Suggested Questions", expanded=False):

        st.markdown("""
- Summarize the business model.
- What are the biggest business risks?
- Explain the revenue growth.
- What are the key financial highlights?
- Describe the competitive landscape.
- What litigation risks exist?
- Summarize Management Discussion & Analysis.
- What are the company's growth opportunities?
""")

    # -------------------------------------------------------
    # Question Input
    # -------------------------------------------------------

    question = st.text_area(
        "Question",
        placeholder="Example: What are the company's biggest business risks?",
        height=140,
    )

    ask = st.button(
        "🚀 Ask Gemini",
        type="primary",
        use_container_width=True,
    )

    if ask:

        if not question.strip():

            st.warning("Please enter a question.")

            st.stop()

        with st.spinner("Analyzing SEC filing..."):

            try:

                result = backend.ask_question(
                    company_name=company["company_folder"],
                    question=question,
                )

                add_chat_message(
                    {
                        "question": question,
                        "answer": result["answer"],
                        "sources": result["sources"],
                    }
                )

                st.rerun()

            except Exception as e:

                st.error(f"Error: {e}")

    # -------------------------------------------------------
    # Conversation History
    # -------------------------------------------------------

    history = get_chat_history()

    st.divider()

    st.subheader("📝 Conversation")

    if not history:

        st.info(
            """
No questions have been asked yet.

Try asking about:

• Business overview

• Revenue growth

• Risk factors

• Cash flow

• Competitive landscape

• Management discussion
"""
        )

        return

    for i, message in enumerate(history, start=1):

        # ---------------- USER ----------------

        with st.chat_message("user", avatar="👤"):

            st.markdown(message["question"])

        # ---------------- ASSISTANT ----------------

        with st.chat_message("assistant", avatar="🤖"):

            st.markdown(message["answer"])

            c1, c2 = st.columns([1, 5])

            with c1:

                st.caption(f"Answer #{i}")

            with c2:

                st.caption("Generated using Gemini + RAG")

            if message.get("sources"):

                with st.expander(
                    f"📚 Source Citations ({len(message['sources'])})",
                    expanded=False,
                ):

                    source_viewer(message["sources"])

        st.markdown("---")

    # -------------------------------------------------------
    # Conversation Summary
    # -------------------------------------------------------

    st.caption(
        f"Conversation contains **{len(history)}** question(s)."
    )