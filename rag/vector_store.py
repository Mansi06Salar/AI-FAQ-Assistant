import faiss
import numpy as np


class VectorStore:
    """
    Stores document embeddings in a FAISS index and performs similarity search.
    """

    def __init__(self, dimension=3072):

        self.dimension = dimension

        self.index = faiss.IndexFlatL2(self.dimension)

        self.chunks = []

    def add_embeddings(self, embeddings, chunks):
        """
        Add embeddings and their corresponding text chunks to the FAISS index.
        """

        vectors = np.array(embeddings).astype("float32")

        self.index.add(vectors)

        self.chunks.extend(chunks)

    def search(self, query_embedding, top_k=3):
        """
        Search the FAISS index for the most similar chunks.
        """

        query_vector = np.array(
            [query_embedding],
            dtype=np.float32
        )

        distances, indices = self.index.search(
            query_vector,
            top_k
        )

        results = []

        for idx in indices[0]:

            if idx != -1:

                results.append(self.chunks[idx])

        return results