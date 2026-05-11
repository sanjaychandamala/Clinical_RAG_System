# Clinical RAG Copilot Demo

A production-style **Generative AI + Retrieval-Augmented Generation (RAG)** sample project built to showcase enterprise AI engineering skills across **LLMs, vector search, FastAPI, healthcare knowledge retrieval, evaluation, and cloud-ready deployment patterns**.

> This project uses fully synthetic sample content. It does not include real patient data, PHI, proprietary healthcare data, or confidential client information.

---

## 🚀 Project Overview

Clinical teams often need fast access to scattered policy, clinical guideline, and operational knowledge. This demo shows how an enterprise AI copilot can retrieve relevant internal knowledge and generate grounded answers with traceable sources.

The project demonstrates:

- RAG-based clinical knowledge search
- Semantic retrieval over synthetic healthcare documents
- Source-grounded response generation pattern
- Evaluation workflow for answer quality
- API-ready backend structure
- Clean GitHub Pages frontend demo
- Cloud-native architecture thinking

---

## 🧠 Key Capabilities

- **Clinical Knowledge Search** — retrieve relevant policy/guideline snippets
- **Grounded AI Responses** — answers include supporting sources
- **Synthetic Healthcare Dataset** — safe demo dataset for public GitHub
- **FastAPI Backend Pattern** — API layer for enterprise integration
- **RAG Engine Module** — modular retrieval and ranking logic
- **Evaluation Module** — sample faithfulness/relevance scoring pattern
- **Interactive Frontend** — simple web UI for portfolio visitors

---

## 🏗️ Architecture

```mermaid
flowchart LR
    A[User Question] --> B[Frontend Demo UI]
    B --> C[FastAPI Endpoint]
    C --> D[RAG Engine]
    D --> E[Embedding / Retrieval Layer]
    E --> F[Synthetic Clinical Knowledge Base]
    D --> G[Context Builder]
    G --> H[LLM Response Layer]
    H --> I[Grounded Answer + Sources]
    I --> B
```

---

## 🛠️ Tech Stack

| Layer | Technologies |
|---|---|
| Frontend | HTML, CSS, JavaScript |
| Backend Pattern | Python, FastAPI |
| AI/RAG | Retrieval-Augmented Generation, Semantic Search, Prompt Engineering |
| Data | JSON Knowledge Base |
| Evaluation | Relevance, Grounding, Source Coverage |
| Deployment Ready | GitHub Pages, Docker-ready structure, Cloud Run / Azure App Service ready |

---

## 📁 Repository Structure

```text
clinical-rag-copilot-demo/
├── index.html
├── styles.css
├── script.js
├── README.md
├── app/
│   ├── rag_engine.py
│   ├── api.py
│   ├── evaluation.py
│   └── requirements.txt
├── data/
│   └── sample_clinical_knowledge.json
├── docs/
│   └── architecture.md
└── assets/
```

---

## ▶️ Run Frontend Demo

Open `index.html` directly in your browser.

For GitHub Pages:

1. Create a new GitHub repo, for example `clinical-rag-copilot-demo`
2. Upload all files
3. Go to **Settings → Pages**
4. Select branch `main` and root folder
5. Open the published site

---

## ▶️ Run Backend Locally

```bash
cd app
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn api:app --reload
```

Then open:

```text
http://127.0.0.1:8000/docs
```

---

## 🧪 Sample Questions

Try asking:

- What should a clinician verify before discharge?
- How does the system handle medication reconciliation?
- What are the escalation steps for abnormal vitals?
- How should clinical documentation be validated?

---

## 💡 Why This Project Matters

This project highlights practical enterprise AI skills:

- Designing RAG systems for real business workflows
- Structuring AI projects for maintainability
- Building safe synthetic demos for public portfolios
- Thinking through production deployment, monitoring, and evaluation
- Translating healthcare knowledge into AI-assisted workflows

---

## 🔒 Responsible AI Notes

This demo follows safe AI design principles:

- No real patient data
- No PHI or confidential records
- Source-grounded answers
- Human-in-the-loop assumption
- Synthetic dataset only
- Not intended for medical advice

---

## 👤 Author

**Sanjay Chandamala**  
Senior Gen AI / ML Engineer | Data Scientist | Cloud AI Engineer

- GitHub: [sanjaychandamala](https://github.com/sanjaychandamala)
- Portfolio: [sanjaychandamala.github.io](https://sanjaychandamala.github.io/)
- LinkedIn: [Sanjay Chandamala](https://www.linkedin.com/in/chandamala-sanjay-reddy-ba3b8932/)
- Email: sanjaychandamala93@gmail.com

---

## ⭐ Suggested GitHub Description

```text
Production-style Clinical RAG Copilot demo using Python, FastAPI, synthetic healthcare knowledge, semantic retrieval, and a GitHub Pages frontend.
```
