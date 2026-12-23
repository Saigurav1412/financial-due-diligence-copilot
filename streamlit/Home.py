import streamlit as st

from components.sidebar import render_sidebar
from components.info_card import info_card
from components.metric_card import metric_card
from utils.styling import load_css

import components.info_card
import components.metric_card
import components.company_card

st.write("Info Card:", components.info_card.__file__)
st.write("Metric Card:", components.metric_card.__file__)
st.write("Company Card:", components.company_card.__file__)


# ==========================================================
# PAGE CONFIGURATION
# ==========================================================

st.set_page_config(
    page_title="Financial Due Diligence Copilot",
    page_icon="💼",
    layout="wide",
    initial_sidebar_state="expanded",
)

load_css()
render_sidebar()


# ==========================================================
# HERO SECTION
# ==========================================================

st.markdown(
    """
# 💼 Financial Due Diligence Copilot

### AI-Powered SEC Filing Analysis Platform
"""
)

st.markdown(
    """
Analyze SEC filings using **Retrieval-Augmented Generation (RAG)**,
**Google Gemini**, and **Semantic Search** to automate financial
due diligence and investment research.

The platform enables analysts, investors, researchers, and finance
professionals to quickly understand SEC filings without manually
reading hundreds of pages.
"""
)

hero1, hero2 = st.columns(2)

with hero1:

    if st.button(
        "💬 Open AI Chat",
        type="primary",
        use_container_width=True,
    ):
        st.switch_page("pages/1_💬_Chat.py")

with hero2:

    if st.button(
        "📄 Generate Due Diligence Report",
        use_container_width=True,
    ):
        st.switch_page("pages/2_📄_Due_Diligence_Report.py")

st.divider()


# ==========================================================
# CORE CAPABILITIES
# ==========================================================

st.subheader("🚀 Core Capabilities")

st.caption(
    "Everything required for AI-powered financial due diligence."
)

left, right = st.columns(2)

with left:

    info_card(
        "📑 SEC Filing Analysis",
        """
Automatically download and process the latest
SEC 10-K filings directly from the SEC EDGAR
database.
"""
    )

    info_card(
        "🧠 AI Question Answering",
        """
Ask natural language questions about
financial statements, business strategy,
operations, management discussion,
competition and risks.
"""
    )

    info_card(
        "📄 Due Diligence Reports",
        """
Generate executive summaries,
business overviews,
financial highlights,
risk assessments,
and investment insights.
"""
    )

with right:

    info_card(
        "🔍 Semantic Search",
        """
Retrieve only the most relevant filing
sections using embeddings and
vector similarity search.
"""
    )

    info_card(
        "📚 Source-Aware Responses",
        """
Every answer is generated directly
from retrieved SEC filing sections,
making responses transparent and
traceable.
"""
    )

    info_card(
        "⚡ Gemini Powered",
        """
Leverage Google's Gemini model
to perform advanced financial
reasoning and document analysis.
"""
    )

st.divider()


# ==========================================================
# WORKFLOW
# ==========================================================

st.subheader("⚙️ Workflow")

st.caption("From SEC filing to financial insights in four simple steps.")

step1, step2, step3, step4 = st.columns(4)

with step1:

    st.success(
        """
### ①

Select Company
"""
    )

with step2:

    st.info(
        """
### ②

Download
Latest 10-K
"""
    )

with step3:

    st.warning(
        """
### ③

Ask Financial
Questions
"""
    )

with step4:

    st.error(
        """
### ④

Generate Due
Diligence Report
"""
    )

st.divider()


# ==========================================================
# TECHNOLOGY STACK
# ==========================================================

st.subheader("🛠 Technology Stack")

st.caption("Modern AI stack powering the application.")

tech1, tech2, tech3, tech4 = st.columns(4)

with tech1:

    info_card(
        "🐍 Backend",
        """
• Python

• Streamlit

• BeautifulSoup

• Requests
"""
    )

with tech2:

    info_card(
        "🤖 AI",
        """
• Google Gemini

• Prompt Engineering

• RAG

• LLM Reasoning
"""
    )

with tech3:

    info_card(
        "📚 Retrieval",
        """
• Sentence Transformers

• ChromaDB

• Vector Search

• Embeddings
"""
    )

with tech4:

    info_card(
        "🌐 Data Source",
        """
• SEC EDGAR

• HTML Parsing

• Filing Processing

• Source Attribution
"""
    )

st.divider()


# ==========================================================
# PROJECT OVERVIEW
# ==========================================================

st.subheader("📊 Project Overview")

st.caption("Core technologies used in the platform.")

m1, m2, m3, m4 = st.columns(4)

with m1:

    metric_card(
        "Supported Filing",
        "10-K",
    )

with m2:

    metric_card(
        "LLM",
        "Gemini 2.5 Flash",
    )

with m3:

    metric_card(
        "Vector DB",
        "ChromaDB",
    )

with m4:

    metric_card(
        "Embeddings",
        "MiniLM-L6-v2",
    )

st.divider()

# ==========================================================
# WHY USE THIS COPILOT
# ==========================================================

st.subheader("🎯 Why Use This Copilot")

st.caption(
    "Built to simplify financial due diligence using AI-powered document understanding."
)

left, right = st.columns(2)

with left:

    info_card(
        "⚡ Save Hours of Manual Review",
        """
Instead of manually reading hundreds of pages,
the application retrieves only the relevant
sections required to answer your financial
questions.
"""
    )

    info_card(
        "🔍 Source-Grounded Responses",
        """
Every generated answer is backed by
retrieved SEC filing content, making
the results transparent, trustworthy,
and easy to verify.
"""
    )

with right:

    info_card(
        "📈 Better Investment Research",
        """
Quickly understand company operations,
financial performance, business strategy,
competitive landscape, and potential risks.
"""
    )

    info_card(
        "🤖 AI Financial Assistant",
        """
Combine Retrieval-Augmented Generation,
semantic search, and Gemini to generate
high-quality financial insights within
seconds.
"""
    )

st.divider()


# ==========================================================
# GETTING STARTED
# ==========================================================

st.subheader("🚀 Getting Started")

st.info(
    """
### Step 1

Open **💬 Chat** from the sidebar.

---

### Step 2

Search for a public company and load
its latest SEC filing.

---

### Step 3

Ask financial questions such as:

• What are the company's biggest risks?

• Summarize revenue growth.

• Explain recent acquisitions.

• What litigation risks are mentioned?

• What is the company's business model?

---

### Step 4

Generate a complete Due Diligence Report
containing:

• Executive Summary

• Business Overview

• Financial Highlights

• Risk Assessment

• Investment Insights

• Source References
"""
)

st.divider()

# ==========================================================
# QUICK ACTIONS
# ==========================================================

st.subheader("🚀 Quick Actions")

action1, action2 = st.columns(2)

with action1:

    if st.button(
        "💬 Start Asking Questions",
        key="quick_chat",
        type="primary",
        use_container_width=True,
    ):
        st.switch_page("pages/1_💬_Chat.py")

with action2:

    if st.button(
        "📄 Generate Due Diligence Report",
        key="quick_report",
        use_container_width=True,
    ):
        st.switch_page("pages/2_📄_Due_Diligence_Report.py")

st.divider()


# ==========================================================
# APPLICATION SUMMARY
# ==========================================================

st.subheader("📌 Platform Highlights")

summary1, summary2, summary3 = st.columns(3)

with summary1:

    st.success(
        """
### 📑 SEC Integration

Automatically downloads
latest 10-K filings
from SEC EDGAR.
"""
    )

with summary2:

    st.success(
        """
### 🔍 AI Retrieval

Uses embeddings and
semantic search to
retrieve relevant sections.
"""
    )

with summary3:

    st.success(
        """
### 🤖 Financial AI

Generates accurate,
source-aware financial
analysis using Gemini.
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
    padding-top:20px;
    padding-bottom:10px;
    color:#6B7280;
">

<h3 style="margin-bottom:10px;">
💼 Financial Due Diligence Copilot
</h3>

<p>
AI-powered financial analysis using
<b>Google Gemini</b>,
<b>ChromaDB</b>,
<b>Sentence Transformers</b>,
and the
<b>SEC EDGAR API</b>.
</p>

<hr style="margin-top:25px;margin-bottom:15px;">

<p style="font-size:14px;">
Version 1.0 • Built with Streamlit
</p>

</div>
""",
    unsafe_allow_html=True,
)