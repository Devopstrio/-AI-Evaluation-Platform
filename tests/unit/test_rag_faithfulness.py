from eval_platform.metrics.rag_faithfulness import RAGFaithfulnessEvaluator

def test_rag_faithfulness_grounded():
    evaluator = RAGFaithfulnessEvaluator()
    contexts = ["All S3 storage buckets must be encrypted using KMS keys."]
    answer = "S3 storage buckets must be encrypted using KMS keys."
    res = evaluator.evaluate_faithfulness(contexts, answer)
    assert res["is_grounded"] is True
    assert res["hallucination_rate"] < 0.3

def test_rag_faithfulness_hallucinated():
    evaluator = RAGFaithfulnessEvaluator()
    contexts = ["Database uses PostgreSQL."]
    answer = "Database uses MongoDB and Redis cluster with Cassandra."
    res = evaluator.evaluate_faithfulness(contexts, answer)
    assert res["is_grounded"] is False
    assert res["hallucination_rate"] > 0.5
