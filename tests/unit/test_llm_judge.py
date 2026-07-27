from eval_platform.judges.llm_judge_evaluator import LLMJudgeEvaluator

def test_llm_judge_pass():
    judge = LLMJudgeEvaluator()
    res = judge.evaluate_response(
        prompt="Explain cloud security",
        generated_text="Cloud security requires KMS encryption and zero-trust IAM.",
        ground_truth="Security standards require KMS encryption and zero-trust IAM policies."
    )
    assert res["judgment"] == "PASS"
    assert res["correctness_score"] > 0.0

def test_llm_judge_empty():
    judge = LLMJudgeEvaluator()
    res = judge.evaluate_response("Test prompt", "", "Ground truth")
    assert res["judgment"] == "FAIL_EMPTY_RESPONSE"
    assert res["correctness_score"] == 0.0
