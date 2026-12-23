from app.rag import retriever
from app.rag.keyword_search import expand_query, keyword_scores

DOCUMENTS = [
    "We face intense competition in all markets",
    "Net cash provided by operating activities | 145,097 | 111,482",
    "Net cash used in investing activities | (17,280)",
]


class FakeStore:

    def get_chunks(self, company_name=None):
        documents = DOCUMENTS if company_name != "unknown" else []

        return {
            "documents": documents,
            "metadatas": [{"chunk_number": i} for i in range(len(documents))],
            # By meaning alone, the first document always wins
            "embeddings": [[1.0, 0.0], [0.9, 0.1], [0.1, 0.9]][:len(documents)],
        }


class FakeEmbedder:

    def get_embedding(self, text):
        return [1.0, 0.0]


def make_retriever(monkeypatch):
    monkeypatch.setattr(retriever, "VectorStore", FakeStore)
    monkeypatch.setattr(retriever, "Embedder", FakeEmbedder)

    return retriever.Retriever()


def test_keywords_bring_up_the_right_figures(monkeypatch):
    result = make_retriever(monkeypatch).retrieve(
        "What was operating cash flow?", top_k=1, company_name="acme"
    )

    assert result["documents"] == [DOCUMENTS[1]]
    assert result["metadatas"] == [{"chunk_number": 1}]


def test_unknown_company_returns_nothing(monkeypatch):
    result = make_retriever(monkeypatch).retrieve(
        "Revenue?", company_name="unknown"
    )

    assert result == {"documents": [], "metadatas": []}


def test_expand_query_uses_filing_terms():
    assert "diluted earnings per share" in expand_query("What is the EPS?")
    assert expand_query("Who are the competitors?") == "Who are the competitors?"


def test_no_shared_words_scores_zero():
    assert keyword_scores("zebra", DOCUMENTS) == [0.0, 0.0, 0.0]
