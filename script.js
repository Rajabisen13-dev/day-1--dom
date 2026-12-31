const paragraphs = [
    "JavaScript is a powerful programming language used to create interactive websites.",
    "Practice makes a person perfect. Keep learning and improving your coding skills.",
    "Web development is an exciting journey where creativity meets technology.",
    "A good programmer writes code that is easy to understand and maintain.",
    "Learning JavaScript DOM helps us build dynamic and interactive web applications."
];

const paragraphElement = document.getElementById("paragraph");
const inputArea = document.getElementById("inputArea");

const timerElement = document.getElementById("timer");
const wpmElement = document.getElementById("wpm");
const accuracyElement = document.getElementById("accuracy");
const mistakesElement = document.getElementById("mistakes");
const bestScoreElement = document.getElementById("bestScore");

const startBtn = document.getElementById("startBtn");
const restartBtn = document.getElementById("restartBtn");
const resultElement = document.getElementById("result");
const themeBtn = document.getElementById("themeBtn");

let time = 60;
let timer = null;
let isRunning = false;
let currentParagraph = "";

let bestScore = Number(localStorage.getItem("bestScore")) || 0;

bestScoreElement.textContent = bestScore;

// Generate Paragraph
function generateParagraph() {

    const randomIndex = Math.floor(Math.random() * paragraphs.length);

    currentParagraph = paragraphs[randomIndex];

    paragraphElement.innerHTML = "";

    currentParagraph.split("").forEach(character => {

        const span = document.createElement("span");

        span.textContent = character;

        paragraphElement.appendChild(span);

    });

}

// Start Test
function startTest() {

    if (isRunning) return;

    isRunning = true;

    inputArea.disabled = false;
    inputArea.focus();

    resultElement.textContent = "";

    startBtn.disabled = true;

    timer = setInterval(() => {

        time--;

        timerElement.textContent = time;

        calculateResults();

        if (time <= 0) {
            finishTest();
        }

    }, 1000);

}

// Calculate Results
function calculateResults() {

    const typedText = inputArea.value;

    const spans = paragraphElement.querySelectorAll("span");

    let correct = 0;
    let mistakes = 0;

    spans.forEach((span, index) => {

        const typedCharacter = typedText[index];

        span.classList.remove("correct", "incorrect");

        if (typedCharacter == null) {
            return;
        }

        if (typedCharacter === span.textContent) {

            span.classList.add("correct");
            correct++;

        } else {

            span.classList.add("incorrect");
            mistakes++;

        }

    });

    const elapsedTime = 60 - time;

    const minutes = elapsedTime / 60;

    const wpm = minutes > 0
        ? Math.round((typedText.length / 5) / minutes)
        : 0;

    const accuracy = typedText.length > 0
        ? Math.round((correct / typedText.length) * 100)
        : 100;

    wpmElement.textContent = wpm;
    accuracyElement.textContent = accuracy + "%";
    mistakesElement.textContent = mistakes;

}

// Finish Test
function finishTest() {

    clearInterval(timer);

    isRunning = false;

    inputArea.disabled = true;
    startBtn.disabled = false;

    const finalWPM = Number(wpmElement.textContent);

    if (finalWPM > bestScore) {

        bestScore = finalWPM;

        localStorage.setItem("bestScore", bestScore);

        bestScoreElement.textContent = bestScore;

    }

    resultElement.textContent =
        `🎉 Test Completed! Your Speed: ${finalWPM} WPM`;

}

// Restart Test
function restartTest() {

    clearInterval(timer);

    time = 60;
    isRunning = false;

    timerElement.textContent = 60;
    wpmElement.textContent = 0;
    accuracyElement.textContent = "100%";
    mistakesElement.textContent = 0;

    inputArea.value = "";
    inputArea.disabled = true;

    startBtn.disabled = false;

    resultElement.textContent = "";

    generateParagraph();

}

// Events
startBtn.addEventListener("click", startTest);

restartBtn.addEventListener("click", restartTest);

inputArea.addEventListener("input", () => {

    if (!isRunning) return;

    calculateResults();

    if (inputArea.value.length >= currentParagraph.length) {
        finishTest();
    }

});

// Theme Toggle
themeBtn.addEventListener("click", () => {

    document.body.classList.toggle("light");

    themeBtn.textContent =
        document.body.classList.contains("light") ? "☀️" : "🌙";

});

// Initial Setup
generateParagraph();