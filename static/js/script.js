const uploadForm = document.getElementById("uploadForm");

uploadForm.addEventListener("submit", async function (event) {

    event.preventDefault();

    const fileInput = document.getElementById("pdfFile");

    const formData = new FormData();

    formData.append("pdf", fileInput.files[0]);

    const response = await fetch("/upload", {

        method: "POST",

        body: formData

    });

    const result = await response.json();

    document.getElementById("uploadStatus").innerText = result.message;

});