import pytest

from app.ingestion import company_lookup

COMPANIES = [
    ("Apple Inc.", "AAPL", 1),
    ("Alphabet Inc.", "GOOGL", 2),
    ("Alphabet Inc.", "GOOG", 2),
    ("Meta Platforms, Inc.", "META", 3),
    ("JPMORGAN CHASE & CO", "JPM", 4),
    ("COCA COLA CO", "KO", 5),
    ("Coca-Cola Consolidated, Inc.", "COKE", 6),
    ("MCDONALDS CORP", "MCD", 7),
    ("Pineapple Financial Inc.", "PAPL", 8),
    ("COMMERCIAL METALS Co", "CMC", 9),
    ("Apple Hospitality REIT, Inc.", "APLE", 10),
]


@pytest.fixture
def search(monkeypatch):

    class Response:

        def raise_for_status(self):
            pass

        def json(self):
            return {
                str(i): {"title": title, "ticker": ticker, "cik_str": cik}
                for i, (title, ticker, cik) in enumerate(COMPANIES)
            }

    monkeypatch.setattr(
        company_lookup.requests, "get", lambda *a, **k: Response()
    )

    return lambda name: [
        c["ticker"] for c in company_lookup.CompanyLookup().search(name)
    ]


@pytest.mark.parametrize("name, tickers", [
    ("Google", ["GOOGL"]),
    ("Facebook", ["META"]),
    ("Meta", ["META"]),
    ("JP Morgan", ["JPM"]),
    ("McDonald's", ["MCD"]),
    ("Coca-Cola", ["KO", "COKE"]),
    ("aapl", ["AAPL"]),
    ("Apple", ["AAPL", "APLE"]),
    ("Apple Inc", ["AAPL"]),
    ("Commercial Met", ["CMC"]),
    ("", []),
    (" .,", []),
    ("No Such Company", []),
])
def test_search(search, name, tickers):
    assert search(name) == tickers
