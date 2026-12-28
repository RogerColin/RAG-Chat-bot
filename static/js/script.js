// ======================================================
// RAG ENGINE
// Frontend JavaScript
// ======================================================

document.addEventListener("DOMContentLoaded", function () {
    const chatContainer = document.getElementById("chatContainer");
    const spinner = document.getElementById("spinnerOverlay");
    const spinnerMessage = document.getElementById("spinnerMessage");
    const uploadForm = document.querySelector('form[action="/upload"]');
    const chatForm = document.querySelector('form[action="/ask"]');
    const pdfInput = document.getElementById("pdfInput");
    const fileNameLabel = document.getElementById("fileNameLabel");
    const questionBox = document.querySelector('input[name="question"]');

    // Keep the newest message in view
    if (chatContainer) {
        chatContainer.scrollTop = chatContainer.scrollHeight;
    }

    // Update the file picker label when a PDF is chosen
    if (pdfInput && fileNameLabel) {
        pdfInput.addEventListener("change", function () {
            if (pdfInput.files && pdfInput.files.length > 0) {
                fileNameLabel.textContent = pdfInput.files[0].name;
            } else {
                fileNameLabel.textContent = "Choose a PDF file";
            }
        });
    }

    // Show loading overlay while uploading & indexing a PDF
    if (uploadForm && spinner) {
        uploadForm.addEventListener("submit", function () {
            if (spinnerMessage) {
                spinnerMessage.textContent = "Indexing document...";
            }
            spinner.classList.add("show");
        });
    }

    // Validate non-empty question and show loading overlay on submit
    if (chatForm && questionBox) {
        chatForm.addEventListener("submit", function (event) {
            if (questionBox.value.trim() === "") {
                event.preventDefault();
                alert("Please enter a question.");
                return;
            }

            if (spinner) {
                if (spinnerMessage) {
                    spinnerMessage.textContent = "Generating answer...";
                }
                spinner.classList.add("show");
            }
        });
    }
});
