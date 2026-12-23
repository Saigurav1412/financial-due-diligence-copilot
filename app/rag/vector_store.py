import chromadb
from app.config import (
    CHUNK_OVERLAP,
    CHUNK_SIZE,
    COLLECTION_NAME,
    EMBEDDING_MODEL,
    INDEX_STATUS_COLLECTION,
    INDEX_VERSION,
    VECTOR_DB_PATH
)

# Companies indexed with other settings are indexed again
INDEX_SETTINGS = (
    f"{INDEX_VERSION}|{EMBEDDING_MODEL}|"
    f"{CHUNK_SIZE}|{CHUNK_OVERLAP}"
)


class VectorStore:

    def __init__(self):

        self.client = chromadb.PersistentClient(
            path=VECTOR_DB_PATH
        )

        self.collection = (
            self.client.get_or_create_collection(
                name=COLLECTION_NAME
            )
        )

        # One entry per fully indexed company
        self.status = (
            self.client.get_or_create_collection(
                name=INDEX_STATUS_COLLECTION
            )
        )

    def add_chunk(
        self,
        chunk_id,
        chunk_text,
        embedding,
        metadata
    ):

        self.collection.add(
            ids=[chunk_id],
            documents=[chunk_text],
            embeddings=[embedding],
            metadatas=[metadata]
        )

    def search(
        self,
        query_embedding,
        top_k=5,
        company_name=None
    ):
        """
        Search the vector database.
        Optionally filter by company.
        """

        if company_name:

            results = self.collection.query(
                query_embeddings=[query_embedding],
                n_results=top_k,
                where={
                    "company": company_name
                }
            )

        else:

            results = self.collection.query(
                query_embeddings=[query_embedding],
                n_results=top_k
            )

        return results

    def remove_company(
        self,
        company_name
    ):
        """
        Removes a company's chunks, including those left
        by an indexing run that did not finish.
        """

        self.status.delete(ids=[company_name])

        self.collection.delete(
            where={
                "company": company_name
            }
        )

    def mark_indexed(
        self,
        company_name,
        total_chunks
    ):
        """
        Records that every chunk was stored.
        """

        self.status.upsert(
            ids=[company_name],
            embeddings=[[0.0]],
            metadatas=[
                {
                    "settings": INDEX_SETTINGS,
                    "chunks": total_chunks
                }
            ]
        )

    def company_exists(
        self,
        company_name
    ):
        """
        Returns True if the company is fully indexed
        with the current settings.
        """

        status = self.status.get(
            ids=[company_name]
        )

        return (
            bool(status["ids"])
            and status["metadatas"][0]["settings"] == INDEX_SETTINGS
        )

    def count(self):

        return self.collection.count()


if __name__ == "__main__":

    store = VectorStore()

    print(
        f"Total Chunks: {store.count()}"
    )