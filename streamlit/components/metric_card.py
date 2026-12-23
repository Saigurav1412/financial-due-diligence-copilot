import streamlit as st


def metric_card(title, value, delta=None):

    delta_html = ""

    if delta:
        delta_html = f"""
        <div style="
            color:#16a34a;
            font-size:14px;
            font-weight:600;
            margin-top:8px;
        ">
            {delta}
        </div>
        """

    st.markdown(
        f"""
        <div style="
            background:white;
            border-radius:14px;
            padding:22px;
            border:1px solid #E5E7EB;
            text-align:center;
            box-shadow:0 2px 8px rgba(0,0,0,0.05);
            min-height:150px;
        ">

        <div style="
            color:#6B7280;
            font-size:15px;
            font-weight:600;
        ">
        {title}
        </div>

        <div style="
            font-size:22px;
            overflow-wrap:anywhere;
            font-weight:700;
            color:#111827;
            margin-top:18px;
        ">
        {value}
        </div>

        {delta_html}

        </div>
        """,
        unsafe_allow_html=True,
    )