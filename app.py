from flask import Flask, render_template, request, jsonify
import os

from rag.pdf_reader import extract_text_from_pdf
from rag.chunker import chunk_text

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/upload", methods=["POST"])
def upload_pdf():

    if "pdf" not in request.files:
        return jsonify({"message": "No file selected."})

    file = request.files["pdf"]

    if file.filename == "":
        return jsonify({"message": "Please choose a PDF."})

    file_path = os.path.join(app.config["UPLOAD_FOLDER"], file.filename)

    file.save(file_path)

    # Read PDF
    text = extract_text_from_pdf(file_path)

    # Chunk Text
    chunks = chunk_text(text)

    print("\n========== CHUNKS ==========\n")

    for i, chunk in enumerate(chunks, start=1):

        print(f"\n------ Chunk {i} ------\n")

        print(chunk)

    print("\n============================\n")

    return jsonify({
        "message": f"PDF uploaded successfully! Created {len(chunks)} chunks."
    })


if __name__ == "__main__":
    app.run(debug=True)