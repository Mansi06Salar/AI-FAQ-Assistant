# 🤖 AI FAQ Assistant

An AI-powered FAQ Assistant that allows users to upload a PDF document and ask questions based on its contents. The application uses Retrieval-Augmented Generation (RAG) with Gemini embeddings and FAISS to retrieve relevant information before generating responses using Google's Gemini model.

---

## 📌 Features

- Upload any text-based PDF document
- Extract text from PDF
- Split document into overlapping chunks
- Generate semantic embeddings using Gemini Embedding Model
- Store embeddings in FAISS vector database
- Retrieve the most relevant chunks for each question
- Generate context-aware answers using Gemini 2.5 Flash
- Maintain short conversation history for follow-up questions
- Simple and responsive web interface

---

## 🛠 Tech Stack

### Backend

- Python
- Flask

### AI / LLM

- Gemini 2.5 Flash
- Gemini Embedding 001

### Vector Database

- FAISS

### Libraries

- google-generativeai
- pypdf
- python-dotenv
- NumPy

### Frontend

- HTML
- CSS
- JavaScript

---

## 📂 Project Structure

```text
AI-FAQ-Assistant/
│
├── app.py
├── gemini_client.py
├── requirements.txt
├── .gitignore
│
├── rag/
│   ├── pdf_reader.py
│   ├── chunker.py
│   ├── embeddings.py
│   ├── vector_store.py
│   ├── retriever.py
│   ├── prompt_builder.py
│   └── pipeline.py
│
├── templates/
│   └── index.html
│
├── static/
│   ├── css/
│   │   └── style.css
│   └── js/
│       └── script.js
│
├── uploads/
└── data/
```

---

## ⚙️ Installation

Clone the repository

```bash
git clone https://github.com/Mansi06Salar/AI-FAQ-Assistant.git
```

Navigate to the project directory

```bash
cd AI-FAQ-Assistant
```

Create a virtual environment

```bash
python -m venv venv
```

Activate the virtual environment

### Windows

```bash
venv\Scripts\activate
```

### Linux / macOS

```bash
source venv/bin/activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

## 🔑 Environment Variables

🔑 Environment Variables

Create a .env file in the project root.

Add your Gemini API Key.

GEMINI_API_KEY=YOUR_API_KEY

You can generate a Gemini API key from Google AI Studio.

## ▶️ Run the Application

```bash
python app.py
```

Open the browser

```
http://127.0.0.1:5000
```

---

## 🚀 How It Works

1. Upload a PDF document.
2. Text is extracted using PyPDF.
3. The document is divided into overlapping chunks.
4. Gemini Embedding Model converts each chunk into a vector.
5. FAISS stores the vectors.
6. User asks a question.
7. The question is converted into an embedding.
8. FAISS retrieves the most relevant chunks.
9. A prompt is created using:
   - Retrieved context
   - Recent conversation history
   - User question
10. Gemini 2.5 Flash generates the final answer.

---
---

## 🏗️ System Architecture

The following diagram illustrates the overall architecture of the AI FAQ Assistant.

![Architecture Diagram](docs/Architecture_Diagram.png)

---

## 💡 Future Improvements

- Support multiple PDF documents
- Persistent vector database
- User authentication
- Chat export
- Streaming AI responses
- Markdown rendering improvements

---

## 👩‍💻 Author

**Mansi Salar**

B.Tech Computer Science Engineering

Jaypee University of Information Technology
