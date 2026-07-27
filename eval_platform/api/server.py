from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import Dict, Any, List, Optional, Union

from eval_platform.judges.llm_judge_evaluator import LLMJudgeEvaluator
from eval_platform.metrics.rag_faithfulness import RAGFaithfulnessEvaluator
from eval_platform.benchmarks.latency_token_bench import LatencyTokenBenchmarker

app = FastAPI(
    title="AI Evaluation Platform REST API Gateway",
    description="Enterprise LLM-as-a-Judge, RAG Faithfulness, Hallucination & Token Latency Benchmarking Engine",
    version="1.0.0"
)

judge = LLMJudgeEvaluator()
rag_eval = RAGFaithfulnessEvaluator()
benchmarker = LatencyTokenBenchmarker()


class HealthResponse(BaseModel):
    status: str
    service: str
    active_evaluators: List[str]


class JudgeEvaluateRequest(BaseModel):
    prompt: str = Field(..., example="What is Devopstrio's cloud security standard?")
    generated_text: str = Field(..., example="Devopstrio enforces KMS encryption and zero-trust IAM.")
    ground_truth: str = Field(..., example="All cloud resources require KMS encryption and zero-trust IAM policies.")


class RAGFaithfulnessRequest(BaseModel):
    context_documents: List[str] = Field(..., example=[
        "Devopstrio Security Policy: All S3 buckets must use KMS customer managed keys."
    ])
    generated_answer: str = Field(..., example="S3 buckets use KMS customer managed keys.")


class BenchmarkRequest(BaseModel):
    prompt_tokens: int = Field(..., example=120)
    generated_tokens: int = Field(..., example=450)
    duration_seconds: float = Field(..., example=1.85)


@app.get("/healthz", response_model=HealthResponse)
def health_check():
    return HealthResponse(
        status="healthy",
        service="AI Evaluation Platform Control Plane",
        active_evaluators=["LLMJudgeEvaluator", "RAGFaithfulnessEvaluator", "LatencyTokenBenchmarker"]
    )


@app.post("/v1/eval/llm-judge")
def evaluate_llm_response(request: JudgeEvaluateRequest):
    """
    Evaluates LLM response correctness and semantic alignment using LLM-as-a-Judge.
    """
    return judge.evaluate_response(
        prompt=request.prompt,
        generated_text=request.generated_text,
        ground_truth=request.ground_truth
    )


@app.post("/v1/eval/rag-faithfulness")
def evaluate_rag_faithfulness(request: RAGFaithfulnessRequest):
    """
    Evaluates RAG faithfulness and calculates hallucination rate against retrieved context documents.
    """
    return rag_eval.evaluate_faithfulness(
        context_documents=request.context_documents,
        generated_answer=request.generated_answer
    )


@app.post("/v1/eval/benchmark-latency")
def benchmark_model_latency(request: BenchmarkRequest):
    """
    Benchmarks LLM token throughput (TPS) and Time-To-First-Token (TTFT) latency metrics.
    """
    return benchmarker.benchmark_model_inference(
        prompt_tokens=request.prompt_tokens,
        generated_tokens=request.generated_tokens,
        duration_seconds=request.duration_seconds
    )
