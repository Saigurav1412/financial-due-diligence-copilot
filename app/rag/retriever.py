import numpy as np

from app.rag.embedder import Embedder
from app.rag.keyword_search import expand_query, keyword_scores
from app.rag.vector_store import VectorStore


def ranks(scores):
    """
    Position of each item when sorted by score, best first.
    """

    order = np.argsort(-np.asarray(scores), kind="stable")

    positions = np.empty(len(order))
    positions[order] = np.arange(len(order))

    return positions


class Retriever:

    # Standard constant for reciprocal rank fusion. A higher
    # value makes the very top positions count for less.
    FUSION_CONSTANT = 60

    def __init__(self):

        self.vector_store = VectorStore()
        self.embedder = Embedder()

    def retrieve(
        self,
        query,
        top_k=5,
        company_name=None
    ):
        """
        Retrieves the most relevant chunks
        for a user's question.

        Combines two rankings: similar meaning (embeddings)
        and shared words (keywords). Tables of figures have
        little meaning to embed, so keywords help find them.
        """

        chunks = self.vector_store.get_chunks(
            company_name
        )

        documents = chunks["documents"]

        if not documents:

            return {
                "documents": [],
                "metadatas": []
            }

        query = expand_query(query)

        # Embeddings are normalized, so the dot product
        # is the cosine similarity
        meaning = np.asarray(chunks["embeddings"]) @ np.asarray(
            self.embedder.get_embedding(query)
        )

        keywords = keyword_scores(query, documents)

        combined = (
            1 / (self.FUSION_CONSTANT + ranks(meaning))
            + 1 / (self.FUSION_CONSTANT + ranks(keywords))
        )

        best = np.argsort(-combined, kind="stable")[:top_k]

        return {
            "documents": [documents[i] for i in best],
            "metadatas": [chunks["metadatas"][i] for i in best]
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