import streamlit as st


def status_badge(status):

    colors = {
        "Ready": "#16a34a",
        "Loading": "#f59e0b",
        "Error": "#ef4444",
    }

    color = colors.get(status, "#6b7280")

    st.markdown(
        f"""
        <div style="
            display:inline-block;
            background:{color};
            color:white;
            padding:6px 18px;
            border-radius:999px;
            font-size:13px;
            font-weight:600;
        ">
            ● {status}
        </div>
        """,
        unsafe_allow_html=True,
    )