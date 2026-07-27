from eval_platform.benchmarks.latency_token_bench import LatencyTokenBenchmarker

def test_latency_benchmarker():
    bench = LatencyTokenBenchmarker()
    res = bench.benchmark_model_inference(prompt_tokens=100, generated_tokens=200, duration_seconds=2.0)
    assert res["benchmark_status"] == "COMPLETED"
    assert res["tokens_per_second"] == 100.0
