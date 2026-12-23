import streamlit as st

from components.company_selector import company_selector
from components.company_card import company_card
from components.report_viewer import report_viewer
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
    page_title="Due Diligence Report",
    page_icon="📄",
    layout="wide",
)

load_css()
render_sidebar()
initialize_session()

# ==========================================================
# HEADER
# ==========================================================

st.markdown(
    """
# 📄 Financial Due Diligence Report

Generate an AI-powered financial due diligence report
using the latest SEC filing.
"""
)

st.caption(
    """
The report includes executive summaries,
business overview,
financial highlights,
risk assessment,
and investment insights.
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
### No Company Selected

Search and load a company to begin.

The application will automatically:

• Download the latest SEC filing

• Parse financial sections

• Build vector embeddings

• Generate a comprehensive due diligence report
"""
    )

    st.stop()

company = get_company()

st.divider()

# ==========================================================
# COMPANY INFORMATION
# ==========================================================

left, right = st.columns([4, 1])

with left:

    company_card(company)

with right:

    st.markdown("### Status")

    status_badge("Ready")

    st.markdown("<br>", unsafe_allow_html=True)

    st.metric(
        "Report",
        "Available"
    )

    st.metric(
        "LLM",
        "Gemini"
    )

    st.metric(
        "Source",
        "SEC EDGAR"
    )

st.divider()

# ==========================================================
# REPORT OVERVIEW
# ==========================================================

st.subheader("📊 Report Contents")

overview1, overview2 = st.columns(2)

with overview1:

    st.success(
        """
### Included Sections

• Executive Summary

• Business Overview

• Financial Highlights

• Management Discussion

• Risk Assessment
"""
    )

with overview2:

    st.success(
        """
### AI Features

• Retrieval-Augmented Generation

• Source-aware Responses

• Financial Reasoning

• SEC Filing Analysis

• Executive Summarization
"""
    )

st.divider()

# ==========================================================
# REPORT
# ==========================================================

st.subheader("📄 Generated Report")

st.caption(
    "The report below is generated directly from the selected company's SEC filing."
)

# ==========================================================
# REPORT VIEWER
# ==========================================================

report_viewer()

st.divider()


# ==========================================================
# REPORT INSIGHTS
# ==========================================================

st.subheader("💡 What's Included in the Report?")

col1, col2, col3 = st.columns(3)

with col1:

    st.info(
        """
### 📈 Financial Analysis

• Revenue Trends

• Profitability

• Cash Flow

• Balance Sheet

• Key Financial Metrics
"""
    )

with col2:

    st.info(
        """
### 🏢 Business Analysis

• Business Model

• Products & Services

• Competitive Position

• Geographic Presence

• Growth Strategy
"""
    )

with col3:

    st.info(
        """
### ⚠️ Risk Analysis

• Business Risks

• Legal Proceedings

• Regulatory Risks

• Cybersecurity

• Market Risks
"""
    )

st.divider()


# ==========================================================
# BEST PRACTICES
# ==========================================================

st.subheader("📌 Best Practices")

tip1, tip2 = st.columns(2)

with tip1:

    st.success(
        """
### Review the Executive Summary

Start with the Executive Summary to quickly
understand the company's overall financial
position before diving into detailed sections.
"""
    )

    st.success(
        """
### Validate AI Findings

Use the report as an assistant, but always
cross-check important financial conclusions
with the original SEC filing.
"""
    )

with tip2:

    st.success(
        """
### Focus on Risk Factors

Pay special attention to:

• Business Risks

• Legal Proceedings

• Debt Obligations

• Market Competition

• Forward Looking Statements
"""
    )

    st.success(
        """
### Look at Prior-Year Figures

The latest 10-K also reports earlier years.
Ask about them in Chat to see how revenue
and profit have changed.
"""
    )

st.divider()


# ==========================================================
# REPORT WORKFLOW
# ==========================================================

st.subheader("⚙️ Report Generation Workflow")

step1, step2, step3, step4 = st.columns(4)

with step1:
    st.success(
        """
### ①

Download

SEC Filing
"""
    )

with step2:
    st.info(
        """
### ②

Parse

Financial Sections
"""
    )

with step3:
    st.warning(
        """
### ③

Retrieve

Relevant Context
"""
    )

with step4:
    st.error(
        """
### ④

Generate

AI Report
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

<h3 style="margin-bottom:8px;">
📄 Financial Due Diligence Copilot
</h3>

<p>
AI-generated reports powered by
<b>Google Gemini</b>,
<b>ChromaDB</b>,
<b>Sentence Transformers</b>,
and the
<b>SEC EDGAR API</b>.
</p>

<hr style="margin-top:20px;margin-bottom:15px;">

<p style="font-size:13px;">
This report is intended to assist financial analysis and
should be reviewed alongside the original SEC filing.
</p>

</div>
""",
    unsafe_allow_html=True,
)