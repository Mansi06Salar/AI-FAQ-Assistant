def build_prompt(context, question, history):
    """
    Build the prompt using:
    - Previous conversation
    - Retrieved PDF context
    - Current question
    """

    history_text = ""

    for item in history:

        role = item["role"].capitalize()

        history_text += f"{role}: {item['content']}\n"

    prompt = f"""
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
"""

    return prompt.strip()