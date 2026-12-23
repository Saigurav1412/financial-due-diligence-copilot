import streamlit as st

from services.backend import BackendService


def initialize_session():
    """
    Initializes all Streamlit session variables.
    This function is safe to call on every page.
    """

    defaults = {

        # Backend Service
        "backend": None,

        # Company Information
        "company": None,
        "company_matches": [],

        # Flags
        "company_loaded": False,

        # Chat
        "chat_history": [],

        # Reports
        "report": None

    }

    for key, value in defaults.items():

        if key not in st.session_state:

            st.session_state[key] = value


def get_backend():
    """
    Returns a single BackendService instance
    for the current Streamlit session.
    """

    initialize_session()

    if st.session_state.backend is None:

        st.session_state.backend = BackendService()

    return st.session_state.backend


def set_company(company):
    """
    Stores the selected company inside the session.
    """

    st.session_state.company = company
    st.session_state.company_loaded = True

    clear_chat()
    clear_report()


def get_company():
    """
    Returns the currently loaded company.
    """

    return st.session_state.company


def company_loaded():
    """
    Returns True if a company has been loaded.
    """

    return st.session_state.company_loaded


def add_chat_message(message):
    """
    Appends a chat response to history.
    """

    st.session_state.chat_history.append(message)


def get_chat_history():
    """
    Returns all chat history.
    """

    return st.session_state.chat_history


def clear_chat():
    """
    Clears the chat history.
    """

    st.session_state.chat_history = []


def set_report(report):
    """
    Stores the generated report.
    """

    st.session_state.report = report


def get_report():
    """
    Returns the generated report.
    """

    return st.session_state.report


def clear_report():
    """
    Clears the report.
    """

    st.session_state.report = None


def clear_company():
    """
    Removes the current company and clears
    related session data.
    """

    st.session_state.company = None
    st.session_state.company_loaded = False

    clear_chat()
    clear_report()


def reset_session():
    """
    Completely resets the Streamlit session.
    """

    st.session_state.clear()