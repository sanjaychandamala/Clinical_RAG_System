# Clinical RAG Copilot Demo Architecture

This document explains the reference architecture for the public portfolio project.

## Goal

Build a safe, synthetic, client-ready project that demonstrates enterprise AI engineering skills without exposing confidential data.

## Core Flow

1. User asks a clinical operations question.
2. Frontend sends the question to an API layer.
3. RAG engine retrieves relevant knowledge snippets.
4. Context builder prepares grounded context.
5. LLM layer generates an answer using retrieved content.
6. Response returns answer + sources.
7. Evaluation layer measures relevance, grounding, and source coverage.

## Production Upgrade Path

| Demo Component | Production Equivalent |
|---|---|
| JSON knowledge file | Document lake / SharePoint / EHR policy repository |
| Lexical retrieval | Embeddings + vector database |
| Browser demo answer | LLM-generated answer with guardrails |
| Simple scoring | Ragas / TruLens / Langfuse evaluation |
| Static frontend | React clinician copilot portal |
| Local FastAPI | Cloud Run / AKS / EKS / GKE service |

## Responsible AI

- Synthetic data only
- No PHI
- Human-in-the-loop design
- Source-grounded responses
- Clear disclaimer that demo is not medical advice
- Evaluation-first AI deployment pattern
