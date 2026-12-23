"""
Opens the real web pages with a stand-in for the backend,
so no filing is downloaded and Gemini is not called.
"""

import pytest
from conftest import ROOT
from streamlit.testing.v1 import AppTest
from utils import session

APPLE = {"company": "Apple Inc.", "ticker": "AAPL", "cik": "0000320193"}
REIT = {"company": "Apple Hospitality REIT, Inc.", "ticker": "APLE", "cik": "1"}
SOURCES = [{"section": "Item 8 - Financial Statements", "chunk_number": 7}]

CHAT = "pages/Chat.py"
REPORT = "pages/Due_Diligence_Report.py"
SETTINGS = "pages/Settings.py"


class FakeBackend:

    def search_companies(self, name):
        matches = {"AAPL": [APPLE], "Apple": [APPLE, REIT]}

        if name not in matches:
            raise ValueError(f"No company found matching '{name}'.")

        return matches[name]

    def load_company(self, company):
        return dict(company)

    def ask_question(self, company_name, question):
        if question == "fail":
            raise RuntimeError("Gemini is busy")

        return {"answer": f"Answer about {company_name}", "sources": SOURCES}

    def generate_report(self, company_name):
        return {"answer": f"Report on {company_name}", "sources": SOURCES}


@pytest.fixture
def app(monkeypatch):
    monkeypatch.setattr(session, "BackendService", FakeBackend)

    return AppTest.from_file(
        str(ROOT / "streamlit" / "Home.py"), default_timeout=30
    ).run()


def open_page(app, page):
    app.switch_page(page).run()
    assert not app.exception

    return app


def click(app, label):
    next(b for b in app.button if label in b.label).click().run()
    assert not app.exception


def load(app, name):
    app.text_input[0].set_value(name)
    click(app, "Load Company")


def page_text(app):
    return "\n".join(item.value for item in app.markdown)


def error_text(app):
    return "\n".join(item.value for item in app.error)


@pytest.mark.parametrize("page", ["Home.py", CHAT, REPORT, SETTINGS])
def test_page_opens_without_errors(app, page):
    open_page(app, page)


@pytest.mark.parametrize("button, title", [
    (0, "AI Financial Assistant"),
    (1, "Financial Due Diligence Report"),
    (2, "AI Financial Assistant"),
    (3, "Financial Due Diligence Report"),
])
def test_home_buttons_open_the_right_page(app, button, title):
    app.button[button].click().run()

    assert not app.exception
    assert f"# 💬 {title}" in page_text(app) or f"# 📄 {title}" in page_text(app)


@pytest.mark.parametrize("page", ["Home.py", SETTINGS])
def test_info_cards_do_not_show_html_as_code(app, page):
    open_page(app, page)
    cards = [m.value for m in app.markdown if "<h4" in m.value]

    # Markdown shows indented lines as code
    assert cards
    assert not any("\n" in card for card in cards)


def test_single_match_loads_straight_away(app):
    load(open_page(app, CHAT), "AAPL")

    assert app.session_state.company["company"] == "Apple Inc."
    assert not app.selectbox


def test_several_matches_let_you_choose(app):
    load(open_page(app, CHAT), "Apple")

    assert app.selectbox[0].options == [
        "Apple Inc. (AAPL)", "Apple Hospitality REIT, Inc. (APLE)"
    ]

    app.selectbox[0].select_index(1).run()
    click(app, "Load Selected Company")

    assert app.session_state.company["ticker"] == "APLE"
    assert not app.selectbox


def test_unknown_company_shows_an_error(app):
    load(open_page(app, CHAT), "Nope")

    assert "No company found matching 'Nope'" in error_text(app)


def test_blank_company_shows_a_warning(app):
    load(open_page(app, CHAT), "  ")

    assert "Please enter a company name." in [w.value for w in app.warning]


def test_chat_shows_answer_and_sources(app):
    load(open_page(app, CHAT), "AAPL")
    app.text_area[0].set_value("Revenue?")
    click(app, "Ask Gemini")

    assert "Revenue?" in page_text(app)
    assert "Answer about apple_inc" in page_text(app)
    assert "Item 8 - Financial Statements" in page_text(app)


def test_chat_shows_gemini_errors(app):
    load(open_page(app, CHAT), "AAPL")
    app.text_area[0].set_value("fail")
    click(app, "Ask Gemini")

    assert "Gemini is busy" in error_text(app)


def test_blank_question_shows_a_warning(app):
    load(open_page(app, CHAT), "AAPL")
    click(app, "Ask Gemini")

    assert "Please enter a question." in [w.value for w in app.warning]


def test_report_is_generated_with_sources(app):
    load(open_page(app, REPORT), "AAPL")
    click(app, "Generate Due Diligence Report")

    assert "Report on apple_inc" in page_text(app)
    assert "Item 8 - Financial Statements" in page_text(app)


def test_loading_another_company_clears_the_chat(app):
    load(open_page(app, CHAT), "AAPL")
    app.text_area[0].set_value("Revenue?")
    click(app, "Ask Gemini")
    load(app, "AAPL")

    assert app.session_state.chat_history == []


@pytest.mark.parametrize("button, company", [
    ("Clear Chat", "Apple Inc."),
    ("Remove Company", "None"),
    ("Reset Session", "None"),
])
def test_settings_update_immediately(app, button, company):
    load(open_page(app, CHAT), "AAPL")
    app.text_area[0].set_value("Revenue?")
    click(app, "Ask Gemini")
    open_page(app, SETTINGS)

    def card(title):
        text = next(m.value for m in app.markdown if title in m.value)

        return text.split("margin-top:18px;")[1].split(">")[1].split("<")[0].strip()

    assert card("Questions Asked") == "1"

    click(app, button)

    assert card("Questions Asked") == "0"
    assert card("Current Company") == company
