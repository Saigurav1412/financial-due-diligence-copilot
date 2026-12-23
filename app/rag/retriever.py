from app.rag.vector_store import VectorStore
from app.rag.embedder import Embedder


class Retriever:

    def __init__(self):

        self.vector_store = VectorStore()
        self.embedder = Embedder()

    def rerank(
        self,
        query,
        documents,
        metadatas
    ):
        """
        Placeholder for future reranking.

        Later this method can:
        - Boost Risk Factors
        - Boost Legal Proceedings
        - Boost Financial Statements
        - Add Cross-Encoder reranking
        """

        return documents, metadatas

    def retrieve(
        self,
        query,
        top_k=5,
        company_name=None
    ):
        """
        Retrieves the most relevant chunks
        for a user's question.
        """

        query_embedding = self.embedder.get_embedding(
            query
        )

        results = self.vector_store.search(
            query_embedding=query_embedding,
            top_k=top_k,
            company_name=company_name
        )

        if (
            not results["documents"]
            or not results["documents"][0]
        ):

            return {
                "documents": [],
                "metadatas": []
            }

        documents = results["documents"][0]

        metadatas = results["metadatas"][0]

        documents, metadatas = self.rerank(
            query=query,
            documents=documents,
            metadatas=metadatas
        )

        return {
            "documents": documents,
            "metadatas": metadatas
        }


if __name__ == "__main__":

    company_name = input(
        "Company Name (Leave blank for all companies): "
    ).strip()

    query = input(
        "Ask a question: "
    ).strip()

    retriever = Retriever()

    results = retriever.retrieve(
        query=query,
        top_k=3,
        company_name=company_name if company_name else None
    )

    if not results["documents"]:

        print("\nNo relevant chunks found.")

    else:

        print("\nRetrieved Chunks\n")

        for i, (doc, meta) in enumerate(
            zip(
                results["documents"],
                results["metadatas"]
            ),
            start=1
        ):

            print("=" * 80)
            print(f"Result {i}")
            print("=" * 80)

            print(meta)

            print()

            print(doc[:1200])

            print("\n")