const uploadForm = document.getElementById("uploadForm");
const uploadStatus = document.getElementById("uploadStatus");

const askButton = document.getElementById("askButton");
const questionInput = document.getElementById("questionInput");

const chatBox = document.getElementById("chatBox");


// ------------------------
// Upload PDF
// ------------------------

uploadForm.addEventListener("submit", async function (event) {

    event.preventDefault();

    const fileInput = document.getElementById("pdfFile");

    if (fileInput.files.length === 0) {

        uploadStatus.innerText = "Please choose a PDF.";

        return;

    }

    const formData = new FormData();

    formData.append("pdf", fileInput.files[0]);

    uploadStatus.innerText = "Uploading PDF...";

    try {

        const response = await fetch("/upload", {

            method: "POST",

            body: formData

        });

        const result = await response.json();

        uploadStatus.innerText = result.message;

        // Clear old conversation when a new PDF is uploaded
        chatBox.innerHTML = "";

    }

    catch (error) {

        uploadStatus.innerText = "Upload failed.";

    }

});


// ------------------------
// Markdown Formatter
// ------------------------

function formatResponse(text) {

    let formatted = text;

    // Bold (**text**)
    formatted = formatted.replace(
        /\*\*(.*?)\*\*/g,
        "<strong>$1</strong>"
    );

    // Bullet points
    formatted = formatted.replace(
        /^\* (.*)$/gm,
        "<li>$1</li>"
    );

    if (formatted.includes("<li>")) {

        formatted = formatted.replace(
            /((<li>.*?<\/li>\s*)+)/gs,
            "<ul>$1</ul>"
        );

    }

    // Line breaks
    formatted = formatted.replace(/\n/g, "<br>");

    return formatted;

}


// ------------------------
// Add Message
// ------------------------

function addMessage(sender, text) {

    const message = document.createElement("div");

    message.className = "message";

    const heading = document.createElement("div");

    heading.className =

        sender === "You"

            ? "user"

            : "ai";

    heading.innerText = sender;

    const body = document.createElement("div");

    body.className = "text";

    body.innerHTML = formatResponse(text);

    message.appendChild(heading);

    message.appendChild(body);

    chatBox.appendChild(message);

    chatBox.scrollTop = chatBox.scrollHeight;

}


// ------------------------
// Ask Question
// ------------------------

async function askQuestion() {

    const question = questionInput.value.trim();

    if (question === "") {

        return;

    }

    addMessage("You", question);

    questionInput.value = "";

    askButton.disabled = true;

    addMessage("AI", "Thinking...");

    try {

        const response = await fetch("/ask", {

            method: "POST",

            headers: {

                "Content-Type": "application/json"

            },

            body: JSON.stringify({

                question: question

            })

        });

        const result = await response.json();

        const lastMessage = chatBox.lastChild.querySelector(".text");

        lastMessage.innerHTML = formatResponse(result.answer);

    }

    catch (error) {

        chatBox.lastChild.querySelector(".text").innerText =

            "Something went wrong.";

    }

    finally {

        askButton.disabled = false;

    }

}


// ------------------------
// Events
// ------------------------

askButton.addEventListener("click", askQuestion);

questionInput.addEventListener("keypress", function (event) {

    if (event.key === "Enter") {

        askQuestion();

    }

});