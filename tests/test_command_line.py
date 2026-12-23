import pytest

from app import main as command_line


class FakePipeline:

    def prepare_company(self, name):
        if name == "Nope":
            raise ValueError("No company found matching 'Nope'.")

        return {"company": "Apple Inc.", "ticker": "AAPL", "cik": "1"}


class FakeClient:

    def ask(self, company_name, question):
        if question == "fail":
            raise RuntimeError("Gemini is busy")

        return {
            "answer": f"Answer about {company_name}",
            "sources": [{"section": "Item 1 - Business"}],
        }

    def generate_due_diligence_report(self, company_name):
        return {"answer": f"Report on {company_name}", "sources": []}


@pytest.fixture
def run(monkeypatch, capsys):
    monkeypatch.setattr(command_line, "Pipeline", FakePipeline)
    monkeypatch.setattr(command_line, "GeminiClient", FakeClient)

    def type_in(*lines):
        answers = iter(lines)
        monkeypatch.setattr("builtins.input", lambda prompt="": next(answers))
        command_line.main()

        return capsys.readouterr().out

    return type_in


def test_question_shows_answer_and_sources(run):
    output = run("Apple", "1", "Revenue?", "4")

    assert "ANSWER" in output
    assert "Answer about apple_inc" in output
    assert "Item 1 - Business" in output


def test_report(run):
    output = run("Apple", "2", "4")

    assert "FINANCIAL DUE DILIGENCE REPORT" in output
    assert "Report on apple_inc" in output


def test_gemini_error_does_not_close_the_app(run):
    output = run("Apple", "1", "fail", "1", "Revenue?", "4")

    assert "Error: Gemini is busy" in output
    assert "Answer about apple_inc" in output


def test_blank_and_wrong_input_is_explained(run):
    output = run("", "Nope", "Apple", "9", "1", "", "3", "exit")

    assert "Please enter a company name." in output
    assert "No company found matching 'Nope'" in output
    assert "Invalid option." in output
    assert "Please enter a question." in output
    assert "Goodbye!" in output
