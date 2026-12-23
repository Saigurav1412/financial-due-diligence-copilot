import re

import streamlit as st


def info_card(title, content):

    # Blank lines separate paragraphs. The HTML is kept on one
    # line because Markdown shows indented lines as code.
    paragraphs = "".join(
        '<p style="color:#4B5563;line-height:1.6;'
        f'font-size:15px;margin:0 0 6px;">{" ".join(part.split())}</p>'
        for part in re.split(r"\n\s*\n", content.strip())
    )

    st.markdown(
        '<div style="background:white;border-radius:14px;'
        'border:1px solid #E5E7EB;padding:20px;margin-bottom:18px;'
        'box-shadow:0 2px 8px rgba(0,0,0,0.05);min-height:190px;">'
        f'<h4 style="margin-bottom:12px;color:#111827;">{title}</h4>'
        f"{paragraphs}</div>",
        unsafe_allow_html=True,
    )
