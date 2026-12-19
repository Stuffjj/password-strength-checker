
const passwordInput = document.getElementById("password");
const toggleButton = document.getElementById("togglePassword");
const analyzeButton = document.getElementById("analyzeBtn");
const resetButton = document.getElementById("resetBtn");

const strengthBar = document.getElementById("strengthBar");
const strengthText = document.getElementById("strengthText");
const scoreText = document.getElementById("scoreText");
const commonWarning = document.getElementById("commonWarning");
const suggestionList = document.getElementById("suggestionList");

// Show or hide password
toggleButton.addEventListener("click", function () {
    const isHidden = passwordInput.type === "password";

    passwordInput.type = isHidden ? "text" : "password";
    toggleButton.textContent = isHidden ? "Hide" : "Show";
});

// Analyze password
analyzeButton.addEventListener("click", async function () {
    const password = passwordInput.value;

    if (!password) {
        strengthText.textContent = "Please enter a password";
        strengthBar.style.width = "0%";
        scoreText.textContent = "Score: - / 4";
        commonWarning.hidden = true;
        suggestionList.innerHTML = "<li>Enter a password to begin.</li>";
        return;
    }

    analyzeButton.disabled = true;
    analyzeButton.textContent = "Analyzing...";

    try {
        const response = await fetch("/analyze", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ password })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Analysis failed.");
        }

        const percentages = [10, 25, 50, 75, 100];
        const colors = [
            "#ef4444",
            "#f97316",
            "#f59e0b",
            "#84cc16",
            "#22c55e"
        ];

        strengthBar.style.width = percentages[data.score] + "%";
        strengthBar.style.backgroundColor = colors[data.score];

        strengthText.textContent = "Strength: " + data.strength;
        scoreText.textContent = "Score: " + data.score + " / 4";

        commonWarning.hidden = !data.common_password;

        suggestionList.innerHTML = "";

        const allSuggestions = [
            ...data.feedback,
            ...data.patterns,
            ...data.suggestions
        ];

        [...new Set(allSuggestions)].forEach(function (suggestion) {
            const item = document.createElement("li");
            item.textContent = suggestion;
            suggestionList.appendChild(item);
        });

    } catch (error) {
        strengthText.textContent = error.message;
        strengthBar.style.width = "0%";
        scoreText.textContent = "Score: - / 4";
        commonWarning.hidden = true;
        suggestionList.innerHTML = "";
    } finally {
        analyzeButton.disabled = false;
        analyzeButton.textContent = "Analyze Password";
    }
});

// Reset the checker
resetButton.addEventListener("click", function () {
    passwordInput.value = "";
    passwordInput.type = "password";

    toggleButton.textContent = "Show";

    strengthBar.style.width = "0%";
    strengthText.textContent = "Not analyzed";
    scoreText.textContent = "Score: - / 4";

    commonWarning.hidden = true;

    suggestionList.innerHTML = "<li>Enter a password to begin.</li>";

    passwordInput.focus();
});
