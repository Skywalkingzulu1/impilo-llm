#!/usr/bin/env python3
"""evaluate.py — Accuracy and performance benchmarks for Impilo Health LLM"""

import json
import time
import subprocess
import argparse


MODEL_PATH = "model/impilo-health-2b-q4_k_m.gguf"
BENCHMARK_PROMPTS = [
    "A 45-year-old patient presents with chest pain radiating to the left arm, shortness of breath, and nausea. List the immediate triage steps and determine urgency level.",
    "Umguli unomkhuhlane, ikhanda elibuhlungu, nomzimba ofudumele. Yini okufanele umsizi wezempilo ayenze?",
    "What are the danger signs in pregnancy that require immediate referral?",
    "Iyini i-TB futhi ibangelwa yini?",
    "A 2-year-old child has diarrhea for 3 days. How should the CHW assess dehydration?",
]


def run_inference(prompt, model_path, n_tokens=128):
    """Run llama.cpp inference and measure timing"""
    cmd = [
        "llama-cli",
        "-m", model_path,
        "-p", prompt,
        "-n", str(n_tokens),
        "--no-display-prompt",
        "-t", "4",
    ]

    start = time.time()
    result = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
    elapsed = time.time() - start

    output = result.stdout.strip()
    token_count = len(output.split())

    return {
        "output": output,
        "time_s": round(elapsed, 2),
        "tokens": token_count,
        "tokens_per_sec": round(token_count / elapsed, 2) if elapsed > 0 else 0,
    }


def measure_memory(model_path):
    """Estimate peak RSS by running inference and parsing /usr/bin/time output"""
    cmd = [
        "/usr/bin/time", "-v",
        "llama-cli",
        "-m", model_path,
        "-p", "Hello",
        "-n", "1",
        "--no-display-prompt",
    ]

    result = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
    mem_line = [l for l in result.stderr.split("\n") if "Maximum resident" in l]
    if mem_line:
        mem_kb = int(mem_line[0].split(":")[-1].strip())
        return round(mem_kb / 1024, 1)  # Convert to MB
    return None


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--model", default=MODEL_PATH)
    parser.add_argument("--benchmark", action="store_true")
    parser.add_argument("--memory", action="store_true")
    args = parser.parse_args()

    results = []

    print(f"=== Impilo Health LLM — Evaluation ===")
    print(f"Model: {args.model}")
    print()

    for i, prompt in enumerate(BENCHMARK_PROMPTS):
        print(f"[{i+1}/{len(BENCHMARK_PROMPTS)] Running inference...")
        print(f"  Prompt: {prompt[:60]}...")
        result = run_inference(prompt, args.model)
        results.append(result)
        print(f"  Time: {result['time_s']}s | Tokens: {result['tokens']} | Speed: {result['tokens_per_sec']} tok/s")
        print(f"  Response: {result['output'][:100]}...")
        print()

    if results:
        avg_tps = sum(r["tokens_per_sec"] for r in results) / len(results)
        avg_time = sum(r["time_s"] for r in results) / len(results)
        print(f"=== Summary ===")
        print(f"Average time: {avg_time:.2f}s")
        print(f"Average speed: {avg_tps:.2f} tok/s")
        print(f"Total prompts: {len(results)}")

    if args.memory:
        print(f"\n=== Memory Profile ===")
        mem = measure_memory(args.model)
        if mem:
            print(f"Peak RSS: {mem} MB")

    # Save results
    output = {
        "model": args.model,
        "timestamp": time.strftime("%Y-%m-%dT%H:%M:%SZ"),
        "results": results,
    }
    with open("evaluation/results.json", "w") as f:
        json.dump(output, f, indent=2)
    print(f"\n[OK] Results saved to evaluation/results.json")


if __name__ == "__main__":
    main()
