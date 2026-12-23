from app.parsing.section_parser import SectionParser
from app.rag.chunker import FilingChunker
from app.rag.vector_store import VectorStore
from app.rag.embedder import Embedder
from app.utils.logger import setup_logger

logger = setup_logger(__name__)


def ingest_chunks(
    company_name,
    file_path,
    filing_type="10-K"
):
    """
    Reads a processed SEC filing, splits it into sections,
    chunks each section, generates embeddings, and stores
    everything in ChromaDB.
    """

    logger.info(
        f"Starting ingestion for {company_name}"
    )

    with open(
        file_path,
        "r",
        encoding="utf-8"
    ) as file:

        text = file.read()

    section_parser = SectionParser()
    chunker = FilingChunker()
    embedder = Embedder()
    vector_store = VectorStore()

    sections = section_parser.parse_sections(text)

    logger.info(
        f"Found {len(sections)} SEC sections."
    )

    vector_store.remove_company(company_name)

    total_chunks = 0

    for section in sections:

        section_name = section["section"]

        chunks = chunker.chunk_text(
            section["text"]
        )

        logger.info(
            f"{section_name}: {len(chunks)} chunks"
        )

        for chunk in chunks:

            embedding = embedder.get_embedding(
                chunk
            )

            chunk_id = (
                f"{company_name.lower()}_"
                f"{filing_type.lower()}_"
                f"{total_chunks}"
            )

            vector_store.add_chunk(
                chunk_id=chunk_id,
                chunk_text=chunk,
                embedding=embedding,
                metadata={
                    "company": company_name,
                    "filing_type": filing_type,
                    "section": section_name,
                    "chunk_number": total_chunks
                }
            )

            total_chunks += 1

    vector_store.mark_indexed(
        company_name,
        total_chunks
    )

    logger.info(
        f"Stored {total_chunks} chunks for {company_name}"
    )

    logger.info("Ingestion Complete")

    return total_chunks


if __name__ == "__main__":

    company_name = input(
        "Company Name: "
    ).strip().lower()

    file_path = (
        f"data/processed/{company_name}/latest_10k.txt"
    )

    ingest_chunks(
        company_name=company_name,
        file_path=file_path
    )