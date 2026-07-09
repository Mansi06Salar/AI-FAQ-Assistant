from rag.pdf_reader import extract_text_from_pdf
from rag.chunker import chunk_text
from rag.embeddings import generate_embeddings
from rag.vector_store import VectorStore
from rag.retriever import Retriever
from rag.prompt_builder import build_prompt

from gemini_client import generate_answer


vector_store = None
retriever = None

# Conversation memory
chat_history = []


def process_pdf(pdf_path):

    global vector_store
    global retriever
    global chat_history

    # New PDF means new conversation
    chat_history.clear()

    text = extract_text_from_pdf(pdf_path)

    chunks = chunk_text(text)

    embeddings = generate_embeddings(chunks)

    vector_store = VectorStore()

    vector_store.add_embeddings(
        embeddings,
        chunks
    )

    retriever = Retriever(vector_store)

    return len(chunks)


def ask_question(question):

    global retriever
    global chat_history

    if retriever is None:

        return "Please upload a PDF first."

    chunks = retriever.retrieve(question)

    if not chunks:

        return "I couldn't find that information in the uploaded PDF."

    context = "\n\n".join(chunks)

    # Last 6 messages only
    recent_history = chat_history[-6:]

    prompt = build_prompt(
        context=context,
        question=question,
        history=recent_history
    )

    answer = generate_answer(prompt)

    chat_history.append({

        "role": "user",

        "content": question

    })

    chat_history.append({

        "role": "assistant",

        "content": answer

    })

    return answer