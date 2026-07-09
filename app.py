from flask import Flask, render_template, request, jsonify
import os

from rag.pipeline import process_pdf, ask_question

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

# Create uploads folder if it doesn't exist
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/upload", methods=["POST"])
def upload_pdf():

    if "pdf" not in request.files:
        return jsonify({
            "success": False,
            "message": "No PDF file received."
        })

    file = request.files["pdf"]

    if file.filename == "":
        return jsonify({
            "success": False,
            "message": "Please select a PDF."
        })

    file_path = os.path.join(
        app.config["UPLOAD_FOLDER"],
        file.filename
    )

    file.save(file_path)

    total_chunks = process_pdf(file_path)

    return jsonify({
        "success": True,
        "message": f"PDF processed successfully! ({total_chunks} chunks indexed)"
    })


@app.route("/ask", methods=["POST"])
def ask():

    data = request.get_json()

    if not data:
        return jsonify({
            "success": False,
            "answer": "Invalid request."
        })

    question = data.get("question", "").strip()

    if question == "":
        return jsonify({
            "success": False,
            "answer": "Please enter a question."
        })

    answer = ask_question(question)

    return jsonify({
        "success": True,
        "answer": answer
    })


if __name__ == "__main__":
    app.run(debug=True)