import streamlit as st

from components.company_selector import company_selector
from components.company_card import company_card
from components.chat_box import chat_box
from components.sidebar import render_sidebar
from components.status_badge import status_badge

from utils.styling import load_css

from utils.session import (
    initialize_session,
    company_loaded,
    get_company,
)

# ==========================================================
# PAGE CONFIGURATION
# ==========================================================

st.set_page_config(
    page_title="AI Financial Chat",
    page_icon="💬",
    layout="wide",
)

load_css()
render_sidebar()
initialize_session()

# ==========================================================
# PAGE HEADER
# ==========================================================

st.markdown(
    """
# 💬 AI Financial Assistant

Chat with SEC filings using
Retrieval-Augmented Generation (RAG)
and Google's Gemini model.
"""
)

st.caption(
    """
Ask questions about business operations,
financial statements, management discussion,
competition, risks and future outlook.
"""
)

st.divider()

# ==========================================================
# COMPANY SELECTION
# ==========================================================

st.subheader("🏢 Select Company")

company_selector()

if not company_loaded():

    st.info(
        """
### No Company Loaded

Start by searching for a public company above.

The application will automatically:

• Download the latest 10-K

• Process the filing

• Create embeddings

• Build a searchable vector database

After that you can begin asking questions.
"""
    )

    st.stop()

company = get_company()

st.divider()

# ==========================================================
# COMPANY DASHBOARD
# ==========================================================

left, right = st.columns([4, 1])

with left:

    company_card(company)

with right:

    st.markdown("### Status")

    status_badge("Ready")

    st.markdown("<br>", unsafe_allow_html=True)

    st.metric(
        "Model",
        "Gemini"
    )

    st.metric(
        "Retriever",
        "ChromaDB"
    )

    st.metric(
        "Embedding",
        "MiniLM"
    )

st.divider()

# ==========================================================
# CHAT SECTION
# ==========================================================

st.subheader("💬 Ask Financial Questions")

st.caption(
    "Ask anything about the loaded SEC filing."
)

# ==========================================================
# SUGGESTED QUESTIONS
# ==========================================================

st.markdown("### 💡 Suggested Questions")

q1, q2 = st.columns(2)

with q1:

    st.info(
        """
**Business**

• What does the company do?

• What are its primary revenue streams?

• Who are the major competitors?

• Summarize the business model.
"""
    )

with q2:

    st.info(
        """
**Financial & Risk**

• Summarize financial performance.

• What are the biggest business risks?

• Explain recent acquisitions.

• What litigation risks exist?
"""
    )

st.divider()


# ==========================================================
# CHAT INTERFACE
# ==========================================================

chat_box()

st.divider()


# ==========================================================
# TIPS
# ==========================================================

st.subheader("📌 Tips for Better Answers")

tip1, tip2, tip3 = st.columns(3)

with tip1:

    st.success(
        """
### 🎯 Be Specific

Instead of asking

*"Tell me about Apple"*

try

*"Summarize Apple's revenue growth in FY2025."*
"""
    )

with tip2:

    st.success(
        """
### 📊 Ask Financial Questions

Examples

• Revenue

• Cash Flow

• Operating Margin

• Debt

• Capital Allocation
"""
    )

with tip3:

    st.success(
        """
### ⚠️ Explore Risks

Examples

• Supply chain risks

• Legal risks

• Cybersecurity risks

• Market competition
"""
    )

st.divider()


# ==========================================================
# EXAMPLE PROMPTS
# ==========================================================

st.subheader("📝 Example Prompts")

examples = [
    "Summarize the company's business model.",
    "What are the key financial highlights?",
    "What risks does management emphasize?",
    "Explain recent acquisitions.",
    "Summarize the Management Discussion & Analysis section.",
    "How does the company generate revenue?",
    "What are the biggest growth opportunities?",
    "What are the major legal proceedings?",
]

for prompt in examples:
    st.markdown(f"• {prompt}")

st.divider()


# ==========================================================
# FOOTER
# ==========================================================

st.markdown(
    """
<div style="
text-align:center;
padding:15px;
color:#6B7280;
">

Financial Due Diligence Copilot

Powered by Google Gemini • ChromaDB • SEC EDGAR • Streamlit

</div>
""",
    unsafe_allow_html=True,
)
