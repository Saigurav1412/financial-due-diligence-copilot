import streamlit as st

from components.sidebar import render_sidebar
from components.metric_card import metric_card
from components.info_card import info_card

from utils.styling import load_css

from utils.session import (
    initialize_session,
    clear_chat,
    clear_company,
    reset_session,
    get_chat_history,
    get_company,
    get_report,
)

from app.config import (
    GEMINI_MODEL,
    CHUNK_SIZE,
    CHUNK_OVERLAP,
    TOP_K,
)

# ==========================================================
# PAGE CONFIGURATION
# ==========================================================

st.set_page_config(
    page_title="Settings",
    page_icon="⚙️",
    layout="wide",
)

load_css()
initialize_session()
render_sidebar()

# ==========================================================
# HEADER
# ==========================================================

st.markdown(
    """
# ⚙️ Application Settings

Configure and monitor the
Financial Due Diligence Copilot.
"""
)

st.caption(
    "View application configuration, AI settings, retrieval parameters and manage your current session."
)

st.divider()

# ==========================================================
# APPLICATION INFORMATION
# ==========================================================

st.subheader("📌 Application Overview")

app1, app2, app3, app4 = st.columns(4)

with app1:
    metric_card("Application", "Copilot")

with app2:
    metric_card("Version", "1.0")

with app3:
    metric_card("Frontend", "Streamlit")

with app4:
    metric_card("Backend", "Python")

st.divider()

# ==========================================================
# AI CONFIGURATION
# ==========================================================

st.subheader("🤖 AI Configuration")

left, right = st.columns(2)

with left:

    info_card(
        "Large Language Model",
        f"""
Model

• {GEMINI_MODEL}

Provider

• Google Gemini
"""
    )

    info_card(
        "Embedding Model",
        """
Sentence Transformers

MiniLM-L6-v2
"""
    )

with right:

    info_card(
        "Vector Database",
        """
ChromaDB

Persistent Vector Storage

Semantic Retrieval
"""
    )

    info_card(
        "Retriever",
        """
Semantic Search

Cosine Similarity

Top-K Context Retrieval
"""
    )

st.divider()

# ==========================================================
# RETRIEVAL CONFIGURATION
# ==========================================================

st.subheader("🔍 Retrieval Configuration")

r1, r2, r3 = st.columns(3)

with r1:
    metric_card(
        "Chunk Size",
        CHUNK_SIZE,
    )

with r2:
    metric_card(
        "Chunk Overlap",
        CHUNK_OVERLAP,
    )

with r3:
    metric_card(
        "Top-K",
        TOP_K,
    )

st.divider()

# ==========================================================
# CURRENT SESSION
# ==========================================================

st.subheader("📂 Current Session")

company = get_company()
chat_history = get_chat_history()
report = get_report()

s1, s2, s3 = st.columns(3)

with s1:

    metric_card(
        "Current Company",
        company["company"] if company else "None"
    )

with s2:

    metric_card(
        "Questions Asked",
        len(chat_history)
    )

with s3:

    metric_card(
        "Report Generated",
        "Yes" if report else "No"
    )

st.divider()

# ==========================================================
# SESSION ACTIONS
# ==========================================================

st.subheader("🛠 Session Management")

st.caption(
    "Manage your current workspace and application session."
)

action1, action2, action3 = st.columns(3)

with action1:

    if st.button(
        "🗑 Clear Chat",
        on_click=clear_chat,
        use_container_width=True,
    ):

        st.success("Chat history cleared successfully.")

with action2:

    if st.button(
        "🏢 Remove Company",
        on_click=clear_company,
        use_container_width=True,
    ):

        st.success("Selected company removed.")

with action3:

    if st.button(
        "🔄 Reset Session",
        on_click=reset_session,
        use_container_width=True,
    ):

        st.success("Application session has been reset.")

st.divider()

# ==========================================================
# APPLICATION FEATURES
# ==========================================================

st.subheader("🚀 Platform Capabilities")

left, right = st.columns(2)

with left:

    info_card(
        "Core Features",
        """
• SEC EDGAR Integration

• Multi-company Support

• Financial Question Answering

• AI Due Diligence Reports

• Source-aware Responses

• Semantic Search
"""
    )

    info_card(
        "AI Pipeline",
        """
• Retrieval-Augmented Generation

• Google Gemini

• Sentence Transformers

• ChromaDB Vector Search
"""
    )

with right:

    info_card(
        "Technology Stack",
        """
• Python

• Streamlit

• BeautifulSoup

• ChromaDB

• Google Gemini

• SEC EDGAR API
"""
    )

    info_card(
        "Supported Workflow",
        """
1. Download SEC Filing

2. Parse Document

3. Generate Embeddings

4. Retrieve Context

5. Generate AI Response
"""
    )

st.divider()

# ==========================================================
# SYSTEM INFORMATION
# ==========================================================

st.subheader("📊 System Information")

sys1, sys2, sys3, sys4 = st.columns(4)

with sys1:

    metric_card(
        "Architecture",
        "RAG"
    )

with sys2:

    metric_card(
        "LLM",
        "Gemini"
    )

with sys3:

    metric_card(
        "Vector DB",
        "ChromaDB"
    )

with sys4:

    metric_card(
        "Deployment",
        "Streamlit"
    )

st.divider()

# ==========================================================
# ABOUT
# ==========================================================

st.subheader("ℹ️ About Financial Due Diligence Copilot")

st.markdown(
    """
Financial Due Diligence Copilot is an AI-powered platform that automates the
analysis of SEC filings using Retrieval-Augmented Generation (RAG).

The application combines semantic search, vector databases, and Google's
Gemini model to provide reliable financial insights, executive summaries,
risk analysis, and due diligence reports.

The goal is to help analysts, investors, researchers, and finance
professionals review large SEC filings in minutes instead of hours.
"""
)

st.divider()

# ==========================================================
# FOOTER
# ==========================================================

st.markdown(
    """
<div style="
text-align:center;
padding:20px;
color:#6B7280;
">

<h3 style="margin-bottom:10px;">
⚙️ Financial Due Diligence Copilot
</h3>

<p>
Powered by
<b>Google Gemini</b>,
<b>Sentence Transformers</b>,
<b>ChromaDB</b>,
<b>SEC EDGAR</b>,
and
<b>Streamlit</b>.
</p>

<hr style="margin-top:20px;margin-bottom:15px;">

<p style="font-size:13px;">
Version 1.0 • AI-Powered Financial Analysis Platform
</p>

</div>
""",
    unsafe_allow_html=True,
)
