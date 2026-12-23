import streamlit as st


def info_card(title, content):

    st.markdown(
        f"""
        <div style="
            background:white;
            border-radius:14px;
            border:1px solid #E5E7EB;
            padding:20px;
            margin-bottom:18px;
            box-shadow:0 2px 8px rgba(0,0,0,0.05);
            height:190px;
        ">

        <h4 style="
            margin-bottom:12px;
            color:#111827;
        ">
            {title}
        </h4>

        <p style="
            color:#4B5563;
            line-height:1.7;
            font-size:15px;
        ">
            {content}
        </p>

        </div>
        """,
        unsafe_allow_html=True,
    )