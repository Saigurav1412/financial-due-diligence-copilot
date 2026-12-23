from transformers import AutoTokenizer

from app.config import EMBEDDING_MODEL
from app.rag.chunker import FilingChunker


def test_chunks_fit_the_embedding_model():
    """
    Uses the real tokenizer, which is downloaded once.
    The model ignores anything after 256 tokens.
    """

    table = "\n".join(
        f"Net sales, region {i} | $1,234,567 | (89.1)% | $2,345,678"
        for i in range(100)
    )
    tokenizer = AutoTokenizer.from_pretrained(EMBEDDING_MODEL)
    chunks = FilingChunker().chunk_text(table)

    assert len(chunks) > 1
    assert max(len(tokenizer.encode(chunk)) for chunk in chunks) <= 256
    assert "region 99 " in chunks[-1]
