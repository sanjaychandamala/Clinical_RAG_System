"""
Synthetic Clinical RAG Engine
Author: Sanjay Chandamala

This module demonstrates a clean retrieval pattern for a public portfolio project.
It uses simple lexical scoring so it can run without external API keys.
In production, this layer can be replaced with embeddings + vector database search.
"""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Dict, List

DATA_PATH = Path(__file__).resolve().parents[1] / "data" / "sample_clinical_knowledge.json"


def load_documents() -> List[Dict[str, str]]:
    with DATA_PATH.open("r", encoding="utf-8") as file:
        return json.load(file)


def tokenize(text: str) -> List[str]:
    return [token for token in re.split(r"\W+", text.lower()) if token]


def score_document(question: str, document: Dict[str, str]) -> int:
    question_terms = set(tokenize(question))
    document_text = " ".join([
        document.get("title", ""),
        document.get("category", ""),
        document.get("content", ""),
    ]).lower()
    return sum(1 for term in question_terms if term in document_text)


def retrieve_context(question: str, top_k: int = 2) -> List[Dict[str, str]]:
    documents = load_documents()
    ranked = sorted(
        documents,
        key=lambda doc: score_document(question, doc),
        reverse=True,
    )
    return ranked[:top_k]


def generate_grounded_answer(question: str) -> Dict[str, object]:
    context = retrieve_context(question)
    primary = context[0]

    answer = (
        f"{primary['content']} "
        "Based on the retrieved knowledge, the recommended workflow is to validate the required clinical steps, "
        "document the decision path, and escalate exceptions to the appropriate clinical owner."
    )

    return {
        "question": question,
        "answer": answer,
        "sources": [
            {"id": doc["id"], "title": doc["title"], "category": doc["category"]}
            for doc in context
        ],
    }


if __name__ == "__main__":
    sample_question = "What should a clinician verify before discharge?"
    print(generate_grounded_answer(sample_question))
