import ollama

from sklearn.metrics.pairwise import (
    cosine_similarity
)


class EmbeddingService:

    def create_embedding(
        self,
        text: str
    ):

        response = ollama.embeddings(

            model="nomic-embed-text",

            prompt=text
        )

        return response["embedding"]

    def similarity(
        self,
        embedding1,
        embedding2
    ):

        similarity = cosine_similarity(
            [embedding1],
            [embedding2]
        )

        return similarity[0][0]