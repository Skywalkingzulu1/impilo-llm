#!/usr/bin/env python3
"""prompt_perf_test.py — Quick latency benchmark for a single prompt"""

import subprocess
import time
import sys

MODEL = "model/impilo-health-2b-q4_k_m.gguf"

prompts = {
    "english_triage": "A 45-year-old patient presents with chest pain radiating to the left arm, shortness of breath, and nausea. List the immediate triage steps and determine urgency level.",
    "zulu_triage": "Umguli unomkhuhlane, ikhanda elibuhlungu, nomzimba ofudumele. Yini okufanele umsizi wezempilo ayenze?",
    "pregnancy_danger": "What are the danger signs in pregnancy that require immediate referral?",
}

print(f"{'Prompt':20s} {'Time':8s} {'Tokens':8s} {'TPS':8s}")
print("-" * 50)

for name, prompt in prompts.items():
    cmd = [
        "llama-cli",
        "-m", MODEL,
        "-p", prompt,
        "-n", "128",
        "--no-display-prompt",
        "-t", "4",
    ]

    start = time.time()
    result = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
    elapsed = time.time() - start
    output = result.stdout.strip()
    tokens = len(output.split())
    tps = round(tokens / elapsed, 2) if elapsed > 0 else 0

    print(f"{name:20s} {elapsed:>6.2f}s {tokens:>6d}  {tps:>6.2f}")
