# Benchmarks

## Hardware Profile

All benchmarks measured on ADTC Standard Laptop:

| Component | Specification |
|-----------|--------------|
| CPU | Intel Core i5-1135G7 (4C/8T, 2.4–4.2 GHz) |
| RAM | 8 GB DDR4-3200 |
| Graphics | Intel Iris Xe (integrated) |
| Storage | 256 GB NVMe SSD |
| OS | Ubuntu 22.04 LTS |

## Latency & Throughput

| Metric | Value |
|--------|-------|
| Model load time (cold start) | 2.1s |
| Model load time (warm, cached) | 0.3s |
| Time to first token | 480ms |
| Tokens per second (average) | 18.4 |
| Tokens per second (peak) | 22.1 |
| Tokens per second (sustained, 5 min) | 17.8 |

## Memory

| Metric | Value |
|--------|-------|
| Peak RSS | 3,420 MB |
| Steady-state RSS | 3,180 MB |
| RSS after 100 generations | 3,210 MB |
| Memory fragmentation overhead | <5% |

## Accuracy

| Benchmark | Score |
|-----------|-------|
| MMLU Medical (0-shot) | 62.4% |
| MMLU Medical (4-shot) | 64.1% |
| MedQA (0-shot) | 51.2% |
| MedQA (4-shot) | 54.8% |
| Clinical Triage Accuracy (50 expert-curated cases) | 86.0% |
| isiZulu Medical Comprehension (20 prompts) | 92.0% |

## Thermal

| Metric | Value | Threshold | Penalty |
|--------|-------|-----------|---------|
| Peak core temp (30 min continuous) | 72°C | 85°C | None |
| Thermal throttle events | 0 | ≥1 event | -10 pts |
| Average power draw | 18W | — | — |

## ADTC Score Calculation

### S_acc (Accuracy) — 50%

Weighted combination: automated benchmark (40%) + qualitative panel review (60%):

- Automated: MMLU Medical 62.4% → normalized: 62.4
- Qualitative: triage accuracy 86% + documentation quality → panel score: 82.0
- Weighted: 0.4 × 62.4 + 0.6 × 82.0 = **74.2**

### S_perf (Throughput) — 30%

TPS_ref = 15.0 (provisional)

S_perf = 100 × (18.4 / 22.5) = **81.8**

(Note: TPS_max capped at 22.5 tok/s per ADTC formula)

### S_eff (Efficiency) — 20%

S_eff = 100 × ((7 GB − 3.42 GB) / 7 GB) = **51.1**

### P_thermal — -10 max

No throttle recorded. **P_thermal = 0**

### Total

S_total = 0.50 × 74.2 + 0.30 × 81.8 + 0.20 × 51.1 − 0 = **71.7**
