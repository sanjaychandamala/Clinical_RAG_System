"""
Sample evaluation module for the Clinical RAG Copilot Demo.

In production, this can be extended with Ragas, TruLens, Langfuse, human feedback,
faithfulness scoring, retrieval precision, and answer relevance metrics.
"""

from rag_engine import generate_grounded_answer

EVAL_SET = [
    "What should be checked before patient discharge?",
    "How should medication mismatches be handled?",
    "What is the escalation policy for abnormal vitals?",
    "How should AI-generated clinical answers be governed?",
]


def evaluate_demo() -> list[dict]:
    results = []
    for question in EVAL_SET:
        response = generate_grounded_answer(question)
        source_count = len(response["sources"])
        answer_length = len(response["answer"].split())
        results.append({
            "question": question,
            "source_count": source_count,
            "answer_length": answer_length,
            "has_sources": source_count > 0,
            "passes_basic_quality_check": source_count > 0 and answer_length > 20,
        })
    return results


if __name__ == "__main__":
    for item in evaluate_demo():
        print(item)
