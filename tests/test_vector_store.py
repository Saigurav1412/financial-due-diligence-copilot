import pytest

from app.rag import ingest_chunks as ingest
from app.rag import vector_store


class FakeEmbedder:

    def get_embedding(self, text):
        return [float(len(text)), 1.0]


class FakeChunker:

    def chunk_text(self, text):
        return text.split()


@pytest.fixture
def store(monkeypatch, tmp_path):
    monkeypatch.setattr(vector_store, "VECTOR_DB_PATH", str(tmp_path / "db"))
    monkeypatch.setattr(ingest, "Embedder", FakeEmbedder)
    monkeypatch.setattr(ingest, "FilingChunker", FakeChunker)

    return vector_store.VectorStore()


@pytest.fixture
def filing(tmp_path):
    path = tmp_path / "filing.txt"
    path.write_text("one two three four")

    return str(path)


def test_interrupted_indexing_is_repaired(store, filing, monkeypatch):
    add_chunk = vector_store.VectorStore.add_chunk

    def fail_on_third(self, **chunk):
        if chunk["metadata"]["chunk_number"] == 2:
            raise RuntimeError("interrupted")
        add_chunk(self, **chunk)

    with monkeypatch.context() as patch:
        patch.setattr(vector_store.VectorStore, "add_chunk", fail_on_third)

        with pytest.raises(RuntimeError):
            ingest.ingest_chunks("acme", filing)

    assert store.count() == 2
    assert not store.company_exists("acme")

    ingest.ingest_chunks("acme", filing)

    assert store.count() == 4
    assert store.company_exists("acme")


def test_changed_settings_need_a_new_index(store, filing, monkeypatch):
    ingest.ingest_chunks("acme", filing)
    monkeypatch.setattr(vector_store, "INDEX_SETTINGS", "changed")

    assert not store.company_exists("acme")
