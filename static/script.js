
async function classifyEmail() {

    console.log("Analyze button clicked!");

    const emailInput = document.getElementById("emailInput");
    const result = document.getElementById("result");
    const button = document.getElementById("classifyBtn");

    const email = emailInput.value.trim();

    if (!email) {
        result.className = "result error";
        result.textContent = "Please enter an email.";
        return;
    }

    button.disabled = true;
    button.textContent = "Analyzing...";

    result.className = "result";
    result.textContent = "Analyzing your email...";

    try {

        console.log("Sending request to Flask...");

        const response = await fetch("/predict", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                email: email
            })
        });

        const data = await response.json();

        console.log("Flask response:", data);

        if (!response.ok) {
            throw new Error(data.error || "Prediction failed");
        }

        result.className = "result " +
            (data.prediction === "Spam" ? "spam" : "ham");

        result.replaceChildren();

        const heading = document.createElement("h3");
        heading.textContent = data.prediction === "Spam"
            ? "Spam Detected!"
            : "Legitimate Email";

        const prediction = document.createElement("p");
        prediction.textContent = "Prediction: " + data.prediction;

        const confidence = document.createElement("p");
        confidence.textContent = data.confidence !== null
            ? "Confidence: " + data.confidence + "%"
            : "Confidence: Not available";

        result.append(heading, prediction, confidence);

        // Refresh database history
        if (typeof loadHistory === "function") {
            await loadHistory();
        }

    } catch (error) {

        console.error("Prediction error:", error);

        result.className = "result error";
        result.textContent = "Error: " + error.message;

    } finally {

        button.disabled = false;
        button.textContent = "Analyze Email";

    }
}
