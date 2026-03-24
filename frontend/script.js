let MODELS = {};
let modelsLoaded = false;

document.addEventListener("DOMContentLoaded", () => {
    loadModels();

    document.getElementById("sendBtn").addEventListener("click", sendQuestion);
    document.getElementById("resetBtn").addEventListener("click", resetForm);
    document.getElementById("provider").addEventListener("change", updateModels);

    // for sending with Enter key (without Shift)
    document.getElementById("question").addEventListener("keydown", function (e) {
        if (e.key === "Enter" && !e.shiftKey) {
            e.preventDefault();
            sendQuestion();
        }
    });

    loadHistory();
});

async function loadModels() {
    if (modelsLoaded) return;
    modelsLoaded = true;

    try {
        const response = await axios.get("http://127.0.0.1:8000/models");
        MODELS = response.data;
        initProviders();
    } catch {
        showError("Failed to load models.");
    }
}

function initProviders() {
    const providerSelect = document.getElementById("provider");
    providerSelect.innerHTML = "";

    Object.keys(MODELS).forEach(p => {
        const opt = document.createElement("option");
        opt.value = p;
        opt.textContent = p;
        providerSelect.appendChild(opt);
    });

    updateModels();
}

function updateModels() {
    const provider = document.getElementById("provider").value;
    const modelSelect = document.getElementById("model");

    modelSelect.innerHTML = "";

    MODELS[provider].forEach(m => {
        const opt = document.createElement("option");
        opt.value = m;
        opt.textContent = m;
        modelSelect.appendChild(opt);
    });
}

function renderCard(data) {
    const answerDiv = document.getElementById("answer");

    answerDiv.innerHTML += `
        <div class="card">
            <div class="meta">
                <span class="badge">${data.provider}</span>
                <span class="badge">${data.latency_ms} ms</span>
                ${data.cached ? '<span class="badge cached">CACHED</span>' : ''}
                ${data.fallback ? '<span class="badge fallback">FALLBACK</span>' : ''}
            </div>
            <p><strong>Q:</strong> ${data.question}</p>
            <p><strong>A:</strong> ${data.answer}</p>
        </div>
    `;

    // scroll down to the Latest answer
    answerDiv.scrollTop = answerDiv.scrollHeight;
}

function loadHistory() {
    const history = JSON.parse(sessionStorage.getItem("history") || "[]");
    history.forEach(renderCard);
}

async function sendQuestion() {
    const provider = document.getElementById("provider").value;
    const model = document.getElementById("model").value;
    const questionInput = document.getElementById("question");
    const question = questionInput.value.trim();
    const btn = document.getElementById("sendBtn");

    if (!question) {
        alert("Please enter a question.");
        return;
    }

    btn.disabled = true;

    const answerDiv = document.getElementById("answer");
    const loadingId = "loading-" + Date.now();

    answerDiv.innerHTML += `<p id="${loadingId}">Thinking...</p>`;

    try {
        const response = await axios.post("http://127.0.0.1:8000/ask", {
            provider,
            model,
            question
        });

        document.getElementById(loadingId)?.remove();

        const data = response.data;

        const item = {
            question,
            answer: data.answer,
            provider: provider,
            latency_ms: data.latency_ms,
            cached: data.cached,
            fallback: data.fallback
        };

        renderCard(item);

        let history = JSON.parse(sessionStorage.getItem("history") || "[]");
        history.push(item);
        sessionStorage.setItem("history", JSON.stringify(history));

        questionInput.value = "";

    } catch (err) {
        document.getElementById(loadingId)?.remove();
        showError(err.response?.data?.detail || "Request failed");
        if (err.response?.status === 429) {
           alert("Rate limit reached. Please wait a few minutes.");
}
    }

    btn.disabled = false;
}

function resetForm() {
    document.getElementById("question").value = "";
    document.getElementById("model").selectedIndex = 0;
    document.getElementById("answer").innerHTML = "";
    sessionStorage.removeItem("history");
}

function showError(msg) {
    alert(msg);
}
