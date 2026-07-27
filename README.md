<div align="center">

<img src="https://raw.githubusercontent.com/Devopstrio/.github/main/assets/Browser_logo.png" height="90" alt="Devopstrio Logo" />

# AI Evaluation Platform

### Enterprise LLM-as-a-Judge, RAG Faithfulness, Hallucination Scorer & Token Benchmarking Control Plane

**LLM-as-a-Judge • RAG Faithfulness • Hallucination Detection • Token Throughput (TPS) • TTFT Latency**

[![AI Eval](https://img.shields.io/badge/Platform-AI_Evaluation_Platform-7B42F6?style=for-the-badge&labelColor=000000)](https://devopstrio.co.uk/)
[![LLM Judge](https://img.shields.io/badge/Judge-LLM_As_A_Judge-0A66C2?style=for-the-badge&labelColor=000000)](https://devopstrio.co.uk/)
[![Faithfulness](https://img.shields.io/badge/RAG-Faithfulness_Scorer-success?style=for-the-badge&labelColor=000000)](https://devopstrio.co.uk/)
[![Infrastructure](https://img.shields.io/badge/IaC-Terraform_Helm_PostgreSQL-623CE4?style=for-the-badge&labelColor=000000)](https://devopstrio.co.uk/)

</div>

---

## 🏛️ Strategic Executive Overview & AI Quality Benchmarking Vision

The **AI Evaluation Platform** provides automated quality control, semantic correctness evaluation, RAG context grounding metrics, and inference latency benchmarking for enterprise Large Language Models (LLMs).

Deploying LLMs into production without continuous evaluation exposes enterprises to hallucinations, inaccurate answers, and high TTFT latencies. This platform provides **Automated LLM-as-a-Judge Semantic Scoring**, **RAG Context Faithfulness & Hallucination Rate Detection**, and **Real-Time Token Throughput Benchmarking**.

![AI Evaluation Platform Architecture](docs/images/architecture_diagram.jpg)

---

## 🔄 System Architecture & Evaluation Pipeline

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

---

## 💎 Core Architectural Subsystems & Feature Breakdown

### 1. ⚖️ LLM-as-a-Judge Evaluator (`eval_platform/judges/`)
* **Semantic Correctness Scoring**: Compares generated text against reference ground truths and assigns pass/fail judgments (`PASS`, `NEEDS_REVISION`, `FAIL_EMPTY_RESPONSE`).

### 2. 🎯 RAG Faithfulness & Hallucination Scorer (`eval_platform/metrics/`)
* **Context Grounding**: Verifies whether model output claims are strictly supported by retrieved context documents and outputs exact hallucination percentages.

### 3. ⚡ Latency & Token Benchmarker (`eval_platform/benchmarks/`)
* **Inference Telemetry**: Measures Time-To-First-Token (TTFT) in milliseconds and generated tokens per second (TPS).

### 4. 🔌 REST Control Plane Gateway (`eval_platform/api/`)
* **Production API**: Exposes FastAPI endpoints for real-time model evaluation, RAG scoring, and benchmark logging.

---

## 📊 Evaluation Metric Definitions & Threshold Matrix

| Evaluation Metric | Target Subsystem | Calculation Method | Passing Threshold | Impact of Failure |
| :--- | :---: | :---: | :---: | :--- |
| **Correctness Score** | `LLMJudgeEvaluator` | Semantic N-Gram Overlap vs Ground Truth | $\ge 0.50$ | Inaccurate business answers |
| **Faithfulness Score** | `RAGFaithfulnessEvaluator` | Claims Grounded in Context Documents | $\ge 0.70$ | Ungrounded LLM responses |
| **Hallucination Rate** | `RAGFaithfulnessEvaluator` | $1.0 - \text{Faithfulness Score}$ | $\le 0.30$ | High risk of hallucinated facts |
| **Token Throughput (TPS)** | `LatencyTokenBenchmarker` | Generated Tokens / Duration (sec) | High TPS | Inference bottleneck |
| **Est. TTFT Latency** | `LatencyTokenBenchmarker` | Time-to-First-Token in Milliseconds | Low TTFT | Degraded user experience |

---

## 📂 Repository Directory & Component Structure

```
-AI-Evaluation-Platform/
├── .github/
│   └── workflows/
│       └── ci.yml               # Automated CI pipeline
├── docs/
│   ├── ARCHITECTURE.md          # Comprehensive architectural specification
│   ├── deployment-guide.md      # Deployment & operational guide
│   └── images/
│       └── architecture_diagram.jpg # High-resolution architecture visual
├── eval_platform/
│   ├── __init__.py
│   ├── judges/
│   │   └── llm_judge_evaluator.py  # LLM-as-a-Judge & correctness scorer
│   ├── metrics/
│   │   └── rag_faithfulness.py     # RAG faithfulness & hallucination scorer
│   ├── benchmarks/
│   │   └── latency_token_bench.py  # TPS & TTFT latency benchmarker
│   └── api/
│       └── server.py               # AI Evaluation FastAPI REST gateway
├── infra/
│   ├── helm/
│   │   └── ai-eval-platform/
│   │       ├── Chart.yaml       # Helm chart definition
│   │       └── values.yaml      # Helm values configuration
│   └── terraform/
│       └── main.tf              # AWS EKS & RDS PostgreSQL module
├── tests/
│   ├── unit/
│   │   ├── test_llm_judge.py     # LLM Judge unit tests
│   │   └── test_rag_faithfulness.py # Faithfulness unit tests
│   └── integration/
│       ├── test_latency_bench.py # Latency benchmarker integration tests
│       └── test_api_server.py   # API server integration tests
├── Dockerfile                   # Production container definition
├── docker-compose.yml           # Container orchestration definition
├── requirements.txt             # Python dependencies
├── pytest.ini                   # Pytest environment config
└── README.md                    # Project documentation
```

---

## 📈 Enterprise Feature Comparison Matrix

| Evaluation Feature | Manual QA Inspection | Generic Prompt Logging | AI Evaluation Platform |
| :--- | :---: | :---: | :---: |
| **LLM-as-a-Judge Scoring** | ❌ (Manual) | ❌ (Logs only) | ✅ **Automated Semantic Correctness Scoring** |
| **RAG Hallucination Metric** | ❌ | ❌ | ✅ **Automated Context Grounding & Hallucination Rate** |
| **TTFT & TPS Benchmarking** | ❌ | Basic Timestamps | ✅ **Sub-Millisecond Token Throughput Benchmarking** |
| **Automated CI/CD Test Pipeline** | ❌ | ❌ | ✅ **Pytest + GitHub Actions CI + Docker** |

---

## 🚀 Quick Start & Evaluation Examples

### 1. Local Setup

```bash
# Clone repository
git clone https://github.com/Devopstrio/-AI-Evaluation-Platform.git
cd -AI-Evaluation-Platform

# Install dependencies
pip install -r requirements.txt
```

### 2. Launch Gateway Server

```bash
uvicorn eval_platform.api.server:app --host 0.0.0.0 --port 8000
```

### 3. Evaluate LLM Response (LLM-as-a-Judge)

```bash
curl -X POST "http://localhost:8000/v1/eval/llm-judge" \
     -H "Content-Type: application/json" \
     -d '{
       "prompt": "What is Devopstrio cloud security policy?",
       "generated_text": "Devopstrio requires KMS encryption and zero-trust IAM.",
       "ground_truth": "All cloud resources require KMS encryption and zero-trust IAM policies."
     }'
```

### 4. Evaluate RAG Faithfulness & Hallucination Rate

```bash
curl -X POST "http://localhost:8000/v1/eval/rag-faithfulness" \
     -H "Content-Type: application/json" \
     -d '{
       "context_documents": ["Devopstrio Security Policy: All S3 buckets must use KMS keys."],
       "generated_answer": "S3 buckets use KMS keys."
     }'
```

### 5. Running Automated Test Suite

```bash
pytest -v tests/
```

<div align="center">

<sub>&copy; 2026 Devopstrio &mdash; Engineering Uninterrupted Global Workforce Productivity.</sub>

</div>
