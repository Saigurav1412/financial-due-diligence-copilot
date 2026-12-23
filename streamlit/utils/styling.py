import streamlit as st


def load_css():
    st.markdown(
        """
        <style>

        /* ===========================
           Main App
        ============================ */

        .main > div {
            padding-top: 1.5rem;
            padding-bottom: 2rem;
        }

        body {
            font-family: "Inter", sans-serif;
        }

        h1, h2, h3 {
            font-weight: 700;
            color: #1f2937;
        }

        p {
            color: #4b5563;
        }

        hr {
            margin-top: 1rem;
            margin-bottom: 1rem;
        }

        /* ===========================
           Sidebar
        ============================ */

        section[data-testid="stSidebar"] {
            background-color: #f8fafc;
            border-right: 1px solid #e5e7eb;
        }

        section[data-testid="stSidebar"] h1,
        section[data-testid="stSidebar"] h2,
        section[data-testid="stSidebar"] h3 {
            color: #111827;
        }

        /* ===========================
           Buttons
        ============================ */

        div.stButton > button {
            width: 100%;
            border-radius: 10px;
            border: none;
            background-color: #2563eb;
            color: white;
            font-weight: 600;
            padding: 0.6rem 1rem;
            transition: 0.25s;
        }

        div.stButton > button p {
            color: white;
        }

        div.stButton > button:hover {
            background-color: #1d4ed8;
            transform: translateY(-2px);
        }

        /* ===========================
           Metrics
        ============================ */

        div[data-testid="metric-container"] {

            background: white;

            border: 1px solid #e5e7eb;

            border-radius: 12px;

            padding: 18px;

            box-shadow: 0 2px 8px rgba(0,0,0,0.05);

            transition: 0.25s;
        }

        div[data-testid="metric-container"]:hover {

            box-shadow: 0 6px 18px rgba(0,0,0,0.10);

            transform: translateY(-2px);
        }

        /* ===========================
           Chat Messages
        ============================ */

        div[data-testid="stChatMessage"] {

            border-radius: 12px;

            padding: 10px;

            border: 1px solid #e5e7eb;

            margin-bottom: 12px;
        }

        /* ===========================
           Text Inputs
        ============================ */

        div[data-baseweb="input"] {

            border-radius: 10px;
        }

        textarea {

            border-radius: 10px !important;
        }

        /* ===========================
           Expanders
        ============================ */

        details {

            border: 1px solid #e5e7eb;

            border-radius: 10px;

            padding: 0.3rem;
        }

        /* ===========================
           Success Boxes
        ============================ */

        div[data-testid="stAlert"] {

            border-radius: 10px;
        }

        /* ===========================
           Download Buttons
        ============================ */

        div.stDownloadButton > button {

            width: 100%;

            border-radius: 10px;
        }

        /* ===========================
           Tables
        ============================ */

        table {

            border-radius: 10px;

            overflow: hidden;
        }

        /* ===========================
           Scrollbar
        ============================ */

        ::-webkit-scrollbar {

            width: 10px;
        }

        ::-webkit-scrollbar-thumb {

            background: #cbd5e1;

            border-radius: 8px;
        }

        ::-webkit-scrollbar-thumb:hover {

            background: #94a3b8;
        }

        /* ===========================
           Footer
        ============================ */

        footer {

            visibility: hidden;
        }

        /* ===========================
           Header
        ============================ */

        header {

            visibility: hidden;
        }

        /* Reopens the sidebar; it sits inside the header */
        [data-testid="stExpandSidebarButton"] {
            visibility: visible;
        }

        </style>
        """,
        unsafe_allow_html=True,
    )