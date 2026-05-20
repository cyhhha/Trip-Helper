const form = document.querySelector("#travel-form");
const promptInput = document.querySelector("#prompt");
const submitButton = document.querySelector("#submit-btn");
const answerBox = document.querySelector("#answer");
const stepsBox = document.querySelector("#steps");

function setLoading(isLoading) {
  submitButton.disabled = isLoading;
  submitButton.textContent = isLoading ? "生成中..." : "生成建议";
}

function renderSteps(steps) {
  if (!steps || steps.length === 0) {
    stepsBox.className = "steps empty";
    stepsBox.textContent = "暂无步骤。";
    return;
  }

  stepsBox.className = "steps";
  stepsBox.innerHTML = steps
    .map((step) => {
      const observation = step.observation
        ? `<div><strong>Observation:</strong> ${escapeHtml(step.observation)}</div>`
        : "";
      return `
        <div class="step">
          <div class="step-title">循环 ${step.iteration}</div>
          <div><strong>LLM:</strong> ${escapeHtml(step.llm_output || "")}</div>
          ${observation}
        </div>
      `;
    })
    .join("");
}

function escapeHtml(value) {
  return String(value)
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;")
    .replaceAll("'", "&#039;");
}

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  const prompt = promptInput.value.trim();
  if (!prompt) {
    return;
  }

  setLoading(true);
  answerBox.className = "answer empty";
  answerBox.textContent = "正在调用模型和工具...";
  renderSteps([]);

  try {
    const response = await fetch("/api/chat", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({ prompt }),
    });

    const data = await response.json();
    answerBox.className = "answer";
    answerBox.textContent = data.answer || "没有返回内容。";
    renderSteps(data.steps || []);
  } catch (error) {
    answerBox.className = "answer";
    answerBox.textContent = `请求失败: ${error.message}`;
  } finally {
    setLoading(false);
  }
});
