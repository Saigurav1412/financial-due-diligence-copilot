from sentence_transformers import SentenceTransformer
from app.config import EMBEDDING_MODEL


class Embedder:

    def __init__(
        self,
        model_name=EMBEDDING_MODEL
    ):

        self.model = SentenceTransformer(
            model_name
        )

    def get_embedding(
        self,
        text
    ):

        return self.model.encode(
            text,
            normalize_embeddings=True
        ).tolist()


if __name__ == "__main__":

    embedder = Embedder()

    text = input("Enter text to embed: ")

    vector = embedder.get_embedding(
        text
    )

    print(f"\nEmbedding Dimension: {len(vector)}")