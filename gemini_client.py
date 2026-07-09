import os

from dotenv import load_dotenv
import google.generativeai as genai

# Load environment variables
load_dotenv()

# Read API key
API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError(
        "GEMINI_API_KEY not found in .env file."
    )

# Configure Gemini
genai.configure(api_key=API_KEY)

# Create model
model = genai.GenerativeModel(
    model_name="models/gemini-2.5-flash"
)


def generate_answer(prompt: str) -> str:
    """
    Generate an answer using Gemini.
    """

    try:
        response = model.generate_content(prompt)

        if hasattr(response, "text") and response.text:
            return response.text.strip()

        return "No response generated."

    

    except Exception as e:

     error = str(e).lower()

    if "429" in error or "quota" in error:
        return (
            "Rate limit reached. "
            "Please wait about one minute and try again."
        )

    return (
        "The AI service is temporarily unavailable. "
        "Please try again."
    )