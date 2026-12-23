import chromadb
from app.config import (
    VECTOR_DB_PATH,
    COLLECTION_NAME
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

    def company_exists(
        self,
        company_name
    ):
        """
        Returns True if the company
        already exists in ChromaDB.
        """

        results = self.collection.get(
            where={
                "company": company_name
            }
        )

        return len(results["ids"]) > 0

    def count(self):

        return self.collection.count()


if __name__ == "__main__":

    store = VectorStore()

    print(
        f"Total Chunks: {store.count()}"
    )