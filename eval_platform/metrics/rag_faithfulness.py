from typing import Dict, Any, List, Optional, Union

class RAGFaithfulnessEvaluator:
    """
    RAG Faithfulness & Hallucination Scoring Engine.
    Evaluates whether generated claims are strictly grounded in retrieved context documents.
    """

    def evaluate_faithfulness(self, context_documents: List[str], generated_answer: str) -> Dict[str, Any]:
        combined_context = " ".join(context_documents).lower()
        answer_words = generated_answer.lower().split()

        grounded_count = sum(1 for w in answer_words if w in combined_context)
        faithfulness_score = min(1.0, grounded_count / max(1, len(answer_words)))
        hallucination_rate = round(1.0 - faithfulness_score, 2)

        return {
            "faithfulness_score": round(faithfulness_score, 2),
            "hallucination_rate": hallucination_rate,
            "is_grounded": faithfulness_score >= 0.7,
            "status": "EVALUATED"
        }
