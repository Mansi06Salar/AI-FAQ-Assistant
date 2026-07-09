from rag.embeddings import (
    generate_query_embedding
)


class Retriever:

    def __init__(self, vector_store):

        self.vector_store = vector_store

    def retrieve(self, question, top_k=3):
        """
        Retrieve the most relevant document chunks
        for the user's question.
        """

        question_embedding = generate_query_embedding(
            question
        )

        results = self.vector_store.search(
            question_embedding,
            top_k
        )

        return results