import pytest

from app.llm import gemini_client


class FakeRetriever:
    """
    Every search returns one shared chunk and one of its own.
    """

    def __init__(self):
        self.searches = 0

    def retrieve(self, query, company_name, top_k):
        if company_name == "unknown":
            return {"documents": [], "metadatas": []}

        self.searches += 1
        number = 100 - self.searches

        return {
            "documents": ["shared text", f"text {number}"],
            "metadatas": [
                {"chunk_number": 5, "section": "Item 1 - Business"},
                {"chunk_number": number, "section": "Item 8 - Financial Statements"},
            ],
        }


@pytest.fixture
def client(monkeypatch):
    monkeypatch.setenv("GEMINI_API_KEY", "test")
    monkeypatch.setattr(gemini_client, "Retriever", FakeRetriever)
    client = gemini_client.GeminiClient()
    monkeypatch.setattr(
        client, "generate",
        lambda prompt, sources: {"answer": prompt, "sources": sources},
    )

    return client


def test_question_sends_the_retrieved_text(client):
    result = client.ask("acme", "What is sold?")

    assert "What is sold?" in result["answer"]
    assert "shared text" in result["answer"]
    assert len(result["sources"]) == 2


def test_report_searches_every_topic_without_repeats(client):
    result = client.generate_due_diligence_report("acme")
    numbers = [source["chunk_number"] for source in result["sources"]]

    assert client.retriever.searches == len(client.REPORT_TOPICS)
    assert numbers == sorted(set(numbers))
    assert result["answer"].count("shared text") == 1
    assert "[Item 8 - Financial Statements]" in result["answer"]


def test_company_without_text_does_not_call_gemini(client):
    assert client.ask("unknown", "Anything?")["sources"] == []
    assert client.generate_due_diligence_report("unknown")["sources"] == []


def test_missing_key_is_explained(monkeypatch):
    monkeypatch.setattr(gemini_client, "load_dotenv", lambda: None)
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)

    with pytest.raises(ValueError, match="GEMINI_API_KEY not found"):
        gemini_client.GeminiClient()
