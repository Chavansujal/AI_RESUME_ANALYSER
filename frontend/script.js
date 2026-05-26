async function analyzeResume() {

    try {

        const resultDiv =
            document.getElementById("result");

        resultDiv.innerHTML = `
        
            <h2>Analyzing Resume...</h2>
            <p>Please wait while AI processes your resume.</p>
        
        `;

        const fileInput =
            document.getElementById("resume");

        const jobDescription =
            document.getElementById("jobDescription").value;

        if (!fileInput.files[0]) {
            resultDiv.innerHTML = `<p class='error-message'>Please upload resume PDF.</p>`;
            return;
        }

        if (!jobDescription.trim()) {
            resultDiv.innerHTML = `<p class='error-message'>Please enter job description.</p>`;
            return;
        }

        const formData = new FormData();

        formData.append(
            "resume",
            fileInput.files[0]
        );

        formData.append(
            "job_description",
            jobDescription
        );

        const apiBase = window.API_BASE_URL || "";
        const apiUrl = apiBase ? `${apiBase.replace(/\/+$/, "")}/analyze` : "/analyze";

        const response = await fetch(apiUrl, {
            method: "POST",
            body: formData
        });

        const data = await response.json();

        resultDiv.innerHTML = `
        
            <h2>Analysis Result</h2>

            <h3>ATS Score</h3>
            <p>${data.ats_score}%</p>

            <h3>Interview Prediction</h3>
            <p>${data.interview_prediction}</p>

            <h3>Missing Keywords</h3>
            <p>${data.missing_keywords.join(", ")}</p>

            <h3>Suggestions</h3>
            <p>${data.suggestions.join("<br>")}</p>
        `;

    } catch (error) {

        console.error(error);

        alert("Error analyzing resume");
    }
}
