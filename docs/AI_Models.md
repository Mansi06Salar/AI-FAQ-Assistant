# AI Models and Frameworks Used

## Large Language Model (LLM)

### Gemini 2.5 Flash

**Purpose:**

- Generates answers to user questions.
- Uses the retrieved document context and conversation history.
- Produces accurate and context-aware responses.

---

## Embedding Model

### Gemini Embedding 001

**Purpose:**

- Converts PDF text chunks into vector embeddings.
- Converts user questions into vector embeddings.
- Enables semantic similarity search.

---

## Vector Database

### FAISS (Facebook AI Similarity Search)

**Purpose:**

- Stores document embeddings.
- Performs nearest-neighbor similarity search.
- Retrieves the most relevant document chunks for answering questions.

---

## Backend Framework

### Flask

**Purpose:**

- Handles HTTP requests.
- Manages PDF upload.
- Processes user questions.
- Serves the web application.

---

## Frontend Technologies

- HTML
- CSS
- JavaScript

**Purpose:**

Provides a simple user interface for uploading PDFs and interacting with the chatbot.

---

## Supporting Libraries

| Library | Purpose |
|----------|---------|
| google-generativeai | Access Gemini API |
| pypdf | Extract text from PDF |
| python-dotenv | Load API key from .env |
| NumPy | Handle embedding vectors |
| FAISS | Vector similarity search |

---

## AI Workflow

1. Upload PDF.
2. Extract text using PyPDF.
3. Split text into chunks.
4. Generate embeddings using Gemini Embedding 001.
5. Store embeddings in FAISS.
6. Convert the user question into an embedding.
7. Retrieve the most relevant chunks.
8. Build the prompt.
9. Generate the final answer using Gemini 2.5 Flash.