import streamlit as st


def source_viewer(sources):
    """
    Displays the SEC filing sources
    used to generate the answer.
    """

    if not sources:
        return

    with st.expander("📚 Sources"):

        for source in sources:

            if "section" in source:

                st.markdown(
                    f"**Section:** {source['section']}"
                )

            if "chunk_number" in source:

                st.markdown(
                    f"Chunk: {source['chunk_number']}"
                )

            st.divider()