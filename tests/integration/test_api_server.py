from fastapi.testclient import TestClient
from eval_platform.api.server import app

client = TestClient(app)

def test_healthz():
    res = client.get("/healthz")
    assert res.status_code == 200
    data = res.json()
    assert data["status"] == "healthy"

def test_llm_judge_endpoint():
    payload = {
        "prompt": "Test prompt",
        "generated_text": "Sample answer",
        "ground_truth": "Sample answer ground truth"
    }
    res = client.post("/v1/eval/llm-judge", json=payload)
    assert res.status_code == 200
    data = res.json()
    assert "judgment" in data

def test_rag_faithfulness_endpoint():
    payload = {
        "context_documents": ["Doc text"],
        "generated_answer": "Doc text"
    }
    res = client.post("/v1/eval/rag-faithfulness", json=payload)
    assert res.status_code == 200
    data = res.json()
    assert data["status"] == "EVALUATED"

def test_benchmark_endpoint():
    payload = {
        "prompt_tokens": 50,
        "generated_tokens": 100,
        "duration_seconds": 1.0
    }
    res = client.post("/v1/eval/benchmark-latency", json=payload)
    assert res.status_code == 200
    data = res.json()
    assert data["tokens_per_second"] == 100.0
