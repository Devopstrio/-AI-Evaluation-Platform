# AI Evaluation Platform Architecture

The **AI Evaluation Platform Control Plane** provides LLM-as-a-Judge semantic correctness evaluation, RAG context faithfulness and hallucination rate scoring, and token throughput / TTFT latency benchmarking.

![AI Evaluation Platform Architecture](images/architecture_diagram.jpg)

## System Flowchart

```mermaid
flowchart TD
    Client[LLM Applications / RAG Pipelines] -->|1. Submit Evaluation Payload| API[AI Evaluation REST API Gateway]
    
    subgraph Evaluation Engine Core
        API --> Judge[LLM-as-a-Judge Evaluator Engine]
        API --> RAGEval[RAG Faithfulness & Hallucination Scorer]
        API --> Bench[Token Throughput & Latency Benchmarker]
        
        Judge --> EvalStore[Evaluation Metrics & Postgres DB Stream]
        RAGEval --> EvalStore
        Bench --> EvalStore
    end

    API -->|2. Provision Helm & Postgres DB| IaC[Helm Charts & Terraform Database Module]
```

## Component Breakdown

1. **AI Evaluation REST Gateway (`eval_platform/api/server.py`)**
   - Exposes REST endpoints (`/healthz`, `/v1/eval/llm-judge`, `/v1/eval/rag-faithfulness`, `/v1/eval/benchmark-latency`).

2. **LLM-as-a-Judge Evaluator (`eval_platform/judges/llm_judge_evaluator.py`)**
   - Scores semantic alignment against reference ground truths and assigns pass/fail judgments.

3. **RAG Faithfulness & Hallucination Scorer (`eval_platform/metrics/rag_faithfulness.py`)**
   - Measures claim grounding against retrieved context documents and calculates hallucination rates.

4. **Latency & Throughput Benchmarker (`eval_platform/benchmarks/latency_token_bench.py`)**
   - Measures Time-To-First-Token (TTFT) and generated tokens per second (TPS).
