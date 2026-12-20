const form = document.getElementById("analyze-form");
const fileInput = document.getElementById("resume");
const fileName = document.getElementById("file-name");
const submitBtn = document.getElementById("submit-btn");
const errorBox = document.getElementById("error");
const results = document.getElementById("results");
let latestReport = null;

fileInput.addEventListener("change", () => {
  fileName.textContent = fileInput.files[0]?.name || "Choose a PDF resume";
});

function renderChips(elementId, items, missing = false) {
  const target = document.getElementById(elementId);
  target.replaceChildren();
  if (!items.length) {
    const empty = document.createElement("span");
    empty.className = "empty";
    empty.textContent = "No items detected.";
    target.append(empty);
    return;
  }
  items.forEach(item => {
    const chip = document.createElement("span");
    chip.className = missing ? "chip missing" : "chip";
    chip.textContent = item;
    target.append(chip);
  });
}

form.addEventListener("submit", async event => {
  event.preventDefault();
  errorBox.hidden = true;
  results.hidden = true;
  if (!fileInput.files.length) {
    errorBox.textContent = "Please select a PDF resume.";
    errorBox.hidden = false;
    return;
  }
  submitBtn.disabled = true;
  submitBtn.textContent = "Analyzing...";
  try {
    const response = await fetch("/api/analyze", { method: "POST", body: new FormData(form) });
    const data = await response.json();
    if (!response.ok) throw new Error(data.detail || "Analysis failed.");
    latestReport = data;
    document.getElementById("score").textContent = data.match_score + "%";
    document.getElementById("skill-score").textContent = data.skill_match + "%";
    document.getElementById("text-score").textContent = data.text_similarity + "%";
    document.getElementById("skill-bar").style.width = data.skill_match + "%";
    document.getElementById("text-bar").style.width = data.text_similarity + "%";
    document.getElementById("score-note").textContent = data.filename;
    renderChips("matched", data.matched_skills);
    renderChips("missing", data.missing_skills, true);
    const list = document.getElementById("suggestions");
    list.replaceChildren();
    data.suggestions.forEach(item => {
      const li = document.createElement("li");
      li.textContent = item;
      list.append(li);
    });
    results.hidden = false;
    results.scrollIntoView({ behavior: "smooth", block: "start" });
  } catch (error) {
    errorBox.textContent = error.message;
    errorBox.hidden = false;
  } finally {
    submitBtn.disabled = false;
    submitBtn.innerHTML = 'Analyze my resume <span>→</span>';
  }
});

document.getElementById("download-btn").addEventListener("click", () => {
  if (!latestReport) return;
  const lines = [
    "CVGenius — RESUME MATCH REPORT",
    "File: " + latestReport.filename,
    "Overall match: " + latestReport.match_score + "%",
    "Skill coverage: " + latestReport.skill_match + "%",
    "Text similarity: " + latestReport.text_similarity + "%",
    "",
    "MATCHED SKILLS",
    ...(latestReport.matched_skills.length ? latestReport.matched_skills : ["None detected"]),
    "",
    "SKILLS TO CONSIDER",
    ...(latestReport.missing_skills.length ? latestReport.missing_skills : ["None detected"]),
    "",
    "SUGGESTIONS",
    ...latestReport.suggestions,
    "",
    "Note: This is an estimate, not a hiring decision."
  ];
  const blob = new Blob([lines.join("\n")], { type: "text/plain" });
  const url = URL.createObjectURL(blob);
  const link = document.createElement("a");
  link.href = url;
  link.download = "resume-analysis-report.txt";
  link.click();
  URL.revokeObjectURL(url);
});
