const form = document.getElementById("designForm");
const description = document.getElementById("description");
const charCount = document.getElementById("charCount");
const button = document.getElementById("generateBtn");
const placeholder = document.getElementById("placeholder");
const loading = document.getElementById("loading");
const result = document.getElementById("result");
const errorBox = document.getElementById("errorBox");

description.addEventListener("input", () => {
  charCount.textContent = description.value.length;
});

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  errorBox.classList.add("hidden");
  result.classList.add("hidden");
  placeholder.classList.add("hidden");
  loading.classList.remove("hidden");
  button.disabled = true;
  button.querySelector("span").textContent = "GENERATING...";

  const payload = {
    description: description.value.trim(),
    category: document.getElementById("category").value,
    style: document.getElementById("style").value,
    fabric: document.getElementById("fabric").value,
    sleeves: document.getElementById("sleeves").value,
    neckline: document.getElementById("neckline").value,
    color: document.getElementById("color").value,
    pattern: document.getElementById("pattern").value
  };

  try {
    const response = await fetch("/generate", {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify(payload)
    });
    const data = await response.json();
    if (!response.ok) throw new Error(data.error || "Something went wrong.");

    const image = document.getElementById("resultImage");
    image.src = data.image_url + "?t=" + Date.now();
    document.getElementById("downloadLink").href = data.image_url;
    document.getElementById("modelInfo").textContent = `${data.model} · ${data.device}`;
    document.getElementById("promptText").textContent = data.prompt;
    result.classList.remove("hidden");
  } catch (error) {
    errorBox.textContent = error.message;
    errorBox.classList.remove("hidden");
    placeholder.classList.remove("hidden");
  } finally {
    loading.classList.add("hidden");
    button.disabled = false;
    button.querySelector("span").textContent = "GENERATE FASHION SKETCH";
  }
});
