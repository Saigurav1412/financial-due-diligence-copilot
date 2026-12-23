"""
Runs download, parsing and indexing together, with
stand-ins for the SEC website and the embedding model.
"""

import pytest

from app.ingestion import sec_downloader
from app.rag import ingest_chunks, vector_store
from app.services.pipeline import Pipeline

ACME = {"company": "Acme Corp.", "ticker": "ACME", "cik": "0000000042"}

FILINGS = {
    "form": ["8-K", "10-K", "10-K"],
    "filingDate": ["2026-03-01", "2026-02-01", "2025-02-01"],
    "accessionNumber": ["1-26-3", "0000000042-26-000002", "1-25-1"],
    "primaryDocument": ["x.htm", "acme-2025.htm", "old.htm"],
}

FILING_HTML = (
    "<p>Item 1. Business</p><p>" + "We make anvils. " * 100 + "</p>"
    "<p>Item 8. Financial Statements</p><table><tr><td>Net income</td><td>$</td>"
    "<td><ix:nonFraction>1,234</ix:nonFraction></td></tr></table>"
)


class FakeEmbedder:

    def get_embedding(self, text):
        return [float(len(text)), 1.0]


class FakeChunker:

    def chunk_text(self, text):
        return [text]


@pytest.fixture
def requested(monkeypatch, tmp_path):
    """
    Works in a temporary folder and records requested URLs.
    """

    urls = []

    class Response:

        text = FILING_HTML

        def raise_for_status(self):
            pass

        def json(self):
            return {"filings": {"recent": FILINGS}}

    def get(url, **options):
        urls.append(url)
        return Response()

    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(sec_downloader.requests, "get", get)
    monkeypatch.setattr(ingest_chunks, "Embedder", FakeEmbedder)
    monkeypatch.setattr(ingest_chunks, "FilingChunker", FakeChunker)
    monkeypatch.setattr(vector_store, "VECTOR_DB_PATH", str(tmp_path / "db"))

    return urls


def test_latest_10k_is_downloaded_and_indexed(requested):
    pipeline = Pipeline()
    pipeline.index_company(ACME)

    assert requested[-1] == (
        "https://www.sec.gov/Archives/edgar/data/42/"
        "000000004226000002/acme-2025.htm"
    )

    chunks = pipeline.vector_store.get_chunks("acme_corp")
    statements = [
        document
        for document, metadata in zip(chunks["documents"], chunks["metadatas"])
        if metadata["section"] == "Item 8 - Financial Statements"
    ]

    assert len(statements) == 1
    assert "Net income | $1,234" in statements[0]


def test_indexed_company_is_not_downloaded_again(requested):
    pipeline = Pipeline()
    pipeline.index_company(ACME)
    downloads = len(requested)
    pipeline.index_company(ACME)

    assert len(requested) == downloads


def test_company_without_a_10k_is_reported(requested, monkeypatch):
    monkeypatch.setitem(FILINGS, "form", ["20-F", "6-K", "6-K"])

    with pytest.raises(ValueError, match="No 10-K filing found"):
        Pipeline().index_company(ACME)
