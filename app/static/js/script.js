const articleInput = document.getElementById("article");
const predictButton = document.getElementById("predict-btn");
const clearButton = document.getElementById("clear-btn");

const charCount = document.getElementById("char-count");
const loading = document.getElementById("loading");
const errorMessage = document.getElementById("error-message");
const resultSection = document.getElementById("result-section");

const predictedCategory = document.getElementById("predicted-category");
const confidence = document.getElementById("confidence");
const probabilityContainer = document.getElementById("probability-container");


// Update character count
articleInput.addEventListener("input", function () {
    charCount.textContent = `${articleInput.value.length} characters`;
});


// Clear article and results
clearButton.addEventListener("click", function () {
    articleInput.value = "";
    charCount.textContent = "0 characters";

    resultSection.classList.add("hidden");
    errorMessage.classList.add("hidden");

    articleInput.focus();
});


// Classify article
predictButton.addEventListener("click", async function () {

    const article = articleInput.value.trim();

    // Validate input
    if (!article) {
        showError("Please enter a news article.");
        return;
    }

    // Reset previous results
    errorMessage.classList.add("hidden");
    resultSection.classList.add("hidden");

    loading.classList.remove("hidden");
    predictButton.disabled = true;
    predictButton.textContent = "Classifying...";

    try {

        const response = await fetch("/predict", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                article: article
            })
        });

        const data = await response.json();

        if (!response.ok || !data.success) {
            throw new Error(data.error || "Prediction failed.");
        }

        displayResult(data.result);

    } catch (error) {

        showError(error.message);

    } finally {

        loading.classList.add("hidden");
        predictButton.disabled = false;
        predictButton.textContent = "Classify Article";
    }
});


// Display prediction result
function displayResult(result) {

    predictedCategory.textContent = result.predicted_category;

    confidence.textContent = `${result.confidence}%`;

    probabilityContainer.replaceChildren();

    for (const [category, probability] of Object.entries(result.probabilities)) {

        const item = document.createElement("div");
        item.className = "probability-item";

        const header = document.createElement("div");
        header.className = "probability-header";

        const categoryName = document.createElement("span");
        categoryName.textContent = category;

        const percentage = document.createElement("span");
        percentage.textContent = `${probability}%`;

        header.appendChild(categoryName);
        header.appendChild(percentage);

        const track = document.createElement("div");
        track.className = "probability-track";

        const fill = document.createElement("div");
        fill.className = "probability-fill";
        fill.style.width = `${probability}%`;

        track.appendChild(fill);

        item.appendChild(header);
        item.appendChild(track);

        probabilityContainer.appendChild(item);
    }

    resultSection.classList.remove("hidden");
}


// Display error message
function showError(message) {

    errorMessage.textContent = message;
    errorMessage.classList.remove("hidden");
}