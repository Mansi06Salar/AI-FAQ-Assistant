# Prompt Used

## System Prompt

The AI FAQ Assistant uses the following prompt to generate responses.

```text
You are an AI FAQ Assistant.

Answer ONLY using the uploaded document.

Rules:

1. Use ONLY the provided context.

2. Use the previous conversation only to understand follow-up questions.

3. Never make up information.

4. If the answer is not present in the context, reply exactly:

I couldn't find that information in the uploaded PDF.

------------------------------------

Previous Conversation

{history_text}

------------------------------------

Context

{context}

------------------------------------

Current Question

{question}

------------------------------------

Answer
```

---

## Prompt Design

The prompt was designed with the following objectives:

- Restrict the model to information present in the uploaded PDF.
- Reduce hallucinations by preventing the model from generating unsupported information.
- Use recent conversation history to answer follow-up questions more accurately.
- Provide consistent responses when information is unavailable.
- Generate concise and context-aware answers.

---

## Prompt Variables

The application dynamically inserts the following values into the prompt before sending it to Gemini.

| Variable | Description |
|----------|-------------|
| `{history_text}` | Previous conversation history |
| `{context}` | Retrieved document chunks from FAISS |
| `{question}` | Current user question |

---

## Why This Prompt?

This prompt follows the Retrieval-Augmented Generation (RAG) approach.

Instead of allowing the language model to answer from its own knowledge, the prompt instructs it to use only the retrieved document context. This improves factual accuracy and ensures responses are based on the uploaded PDF.