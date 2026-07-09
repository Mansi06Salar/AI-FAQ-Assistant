import os

from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()

# Configure Gemini API
genai.configure(
    api_key=os.getenv("GEMINI_API_KEY")
)

EMBEDDING_MODEL = "models/gemini-embedding-001"


def generate_embeddings(texts):
    """
    Generate embeddings for a list of text chunks.

    Parameters:
        texts (list): List of strings.

    Returns:
        list: List of embedding vectors.
    """

    embeddings = []

    for text in texts:

        response = genai.embed_content(
            model=EMBEDDING_MODEL,
            content=text,
            task_type="retrieval_document"
        )

        embeddings.append(response["embedding"])

    return embeddings


def generate_query_embedding(query):
    """
    Generate embedding for a user query.

    Parameters:
        query (str): User question.

    Returns:
        list: Query embedding vector.
    """

    response = genai.embed_content(
        model=EMBEDDING_MODEL,
        content=query,
        task_type="retrieval_query"
    )

    return response["embedding"]