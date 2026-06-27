document.addEventListener("DOMContentLoaded", () => {

    // ==========================
    // Resume Upload
    // ==========================

    const resumeInput = document.getElementById("resume");
    const uploadBox = document.querySelector(".upload-box");

    if (resumeInput && uploadBox) {

        const info = document.createElement("div");
        info.className = "mt-3 fw-semibold";
        uploadBox.appendChild(info);

        function updateFileName(file) {
            if (!file) {
                info.innerHTML = "";
                return;
            }

            info.innerHTML = `
                <i class="fa-solid fa-file-lines text-success"></i>
                ${file.name}
            `;
        }

        resumeInput.addEventListener("change", function () {
            updateFileName(this.files[0]);
        });

        uploadBox.addEventListener("dragover", function (e) {
            e.preventDefault();
            uploadBox.style.borderColor = "#818cf8";
            uploadBox.style.transform = "scale(1.01)";
        });

        uploadBox.addEventListener("dragleave", function () {
            uploadBox.style.borderColor = "";
            uploadBox.style.transform = "";
        });

        uploadBox.addEventListener("drop", function (e) {

            e.preventDefault();

            uploadBox.style.borderColor = "";
            uploadBox.style.transform = "";

            const files = e.dataTransfer.files;

            if (files.length > 0) {

                resumeInput.files = files;

                updateFileName(files[0]);

            }

        });

    }

    // ==========================
    // Form Validation
    // ==========================

    const form = document.querySelector("form");

    if (form) {

        form.addEventListener("submit", function (e) {

            const resume = document.getElementById("resume");

            const jd = document.querySelector(
                "textarea[name='job_description']"
            );

            if (!resume.files.length) {

                e.preventDefault();

                alert("Please upload a resume.");

                return;

            }

            if (!jd.value.trim()) {

                e.preventDefault();

                alert("Please enter a Job Description.");

                return;

            }

            const submitButton = form.querySelector(
                "button[type='submit']"
            );

            submitButton.disabled = true;

            submitButton.innerHTML = `
                <span class="spinner-border spinner-border-sm me-2"></span>
                Analyzing Resume...
            `;

        });

    }

    // ==========================
    // Auto Hide Alerts
    // ==========================

    const alerts = document.querySelectorAll(".alert");

    alerts.forEach(alert => {

        setTimeout(() => {

            alert.classList.remove("show");

            alert.classList.add("fade");

            setTimeout(() => {

                alert.remove();

            }, 500);

        }, 5000);

    });

    // ==========================
    // Smooth Fade Animation
    // ==========================

    const cards = document.querySelectorAll(".glass-card");

    cards.forEach((card, index) => {

        card.style.opacity = "0";

        card.style.transform = "translateY(25px)";

        setTimeout(() => {

            card.style.transition =
                "all .5s ease";

            card.style.opacity = "1";

            card.style.transform =
                "translateY(0)";

        }, index * 120);

    });

    // ==========================
    // Progress Bar Animation
    // ==========================

    const progressBars =
        document.querySelectorAll(".progress-bar");

    progressBars.forEach(bar => {

        const width =
            bar.style.width;

        bar.style.width = "0";

        setTimeout(() => {

            bar.style.width = width;

        }, 300);

    });

});