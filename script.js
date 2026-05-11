const knowledgeBase = [
  {
    id: "DOC-001",
    title: "Discharge Readiness Checklist",
    category: "Care Coordination",
    content: "Before discharge, clinicians should verify medication reconciliation, follow-up appointments, transportation readiness, patient education, and pending lab results. High-risk patients should receive additional review from the care coordination team."
  },
  {
    id: "DOC-002",
    title: "Medication Reconciliation Workflow",
    category: "Medication Safety",
    content: "Medication reconciliation requires comparing home medications, inpatient medication orders, allergy history, and discharge prescriptions. Any mismatch should be reviewed with the attending clinician and pharmacist before final discharge approval."
  },
  {
    id: "DOC-003",
    title: "Abnormal Vitals Escalation Policy",
    category: "Patient Safety",
    content: "Abnormal vital signs should be escalated according to severity. Critical values require immediate nurse notification, provider review, documentation in the clinical record, and follow-up monitoring until the patient stabilizes."
  },
  {
    id: "DOC-004",
    title: "Clinical Documentation Validation",
    category: "Documentation Quality",
    content: "Clinical documentation should be complete, timely, and consistent with the care delivered. Missing diagnosis details, incomplete procedure notes, and conflicting medication instructions should be flagged for provider clarification."
  },
  {
    id: "DOC-005",
    title: "AI Copilot Governance Principles",
    category: "Responsible AI",
    content: "AI-generated clinical responses must be grounded in approved knowledge sources, include citations, avoid unsupported medical advice, and remain subject to clinician review before operational use."
  }
];

function scoreDocument(question, doc) {
  const words = question.toLowerCase().split(/\W+/).filter(Boolean);
  const text = `${doc.title} ${doc.category} ${doc.content}`.toLowerCase();
  return words.reduce((score, word) => score + (text.includes(word) ? 1 : 0), 0);
}

function retrieve(question) {
  return knowledgeBase
    .map(doc => ({ ...doc, score: scoreDocument(question, doc) }))
    .sort((a, b) => b.score - a.score)
    .slice(0, 2);
}

function generateAnswer(question) {
  const docs = retrieve(question);
  const primary = docs[0];
  const secondary = docs[1];

  if (!question.trim()) {
    return `<p class="placeholder">Please enter a question first.</p>`;
  }

  return `
    <h3>Grounded Response</h3>
    <p>${primary.content}</p>
    <p>Based on the retrieved knowledge, the safest operational pattern is to verify required clinical steps, document the decision path, and escalate exceptions to the appropriate clinical owner.</p>
    <div class="source">
      <strong>Sources:</strong><br/>
      ${primary.id} — ${primary.title} (${primary.category})<br/>
      ${secondary.id} — ${secondary.title} (${secondary.category})
    </div>
  `;
}

const questionInput = document.getElementById("questionInput");
const askButton = document.getElementById("askButton");
const answerBox = document.getElementById("answerBox");

askButton.addEventListener("click", () => {
  answerBox.innerHTML = generateAnswer(questionInput.value);
});

document.querySelectorAll(".sample-question").forEach(button => {
  button.addEventListener("click", () => {
    questionInput.value = button.textContent;
    answerBox.innerHTML = generateAnswer(button.textContent);
  });
});
