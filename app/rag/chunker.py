from langchain_text_splitters import RecursiveCharacterTextSplitter
from transformers import AutoTokenizer

from app.config import (
    EMBEDDING_MODEL,
    CHUNK_SIZE,
    CHUNK_OVERLAP
)


class FilingChunker:

    def __init__(
        self,
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP
    ):

        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap

        tokenizer = AutoTokenizer.from_pretrained(
            EMBEDDING_MODEL
        )

        self.splitter = RecursiveCharacterTextSplitter(
            length_function=lambda text: len(
                tokenizer.encode(
                    text,
                    add_special_tokens=False,
                    verbose=False
                )
            ),
            chunk_size=self.chunk_size,
            chunk_overlap=self.chunk_overlap
        )

    def chunk_text(
        self,
        text
    ):

        return self.splitter.split_text(text)

    def chunk_file(
        self,
        file_path
    ):
        """
        Reads a processed filing and
        returns the generated chunks.
        """

        with open(
            file_path,
            "r",
            encoding="utf-8"
        ) as file:

            text = file.read()

        return self.chunk_text(text)


if __name__ == "__main__":

    company_name = input("Company Name: ").lower()

    file_path = (
        f"data/processed/{company_name}/latest_10k.txt"
    )

    chunker = FilingChunker()

    chunks = chunker.chunk_file(
        file_path
    )

    print(
        f"\nTotal Chunks: {len(chunks)}"
    )

    print("\nFirst Chunk:\n")

    print(chunks[0][:1000])