# Phase 1: Ideation — Impilo Health LLM

## The Core Idea

**A quantized, offline-first health LLM that speaks isiZulu and English, runs on 8 GB RAM laptops, and provides clinical triage guidance for South African community health workers.**

## Why This Wins ADTC 2026

### 1. Problem Fit (Judging: 20%)

**Dimension:** Real, specific, felt problem with a named user.

**Our answer:** "A community health worker at a rural KwaZulu-Natal clinic, with an 8 GB government-issued laptop, no internet, and a queue of patients who speak isiZulu. She needs to assess urgency, provide care guidance, and decide on referrals — without cloud AI and without English-only resources."

This is not abstract. This is the daily reality of 50,000+ CHWs in South Africa.

### 2. Solution Fit (Judging: 20%)

**Dimension:** Logic link from problem to solution; one clear core feature.

**Our answer:** One core feature — **offline structured triage in isiZulu/English on 8 GB hardware.** The entire submission is optimized around this single capability. No feature creep. No "also does X, Y, Z."

### 3. Technical Execution (Judging: 20%)

**Dimension:** Working demo, stable end-to-end, real code.

**Our answer:** QLoRA fine-tuning on Gemma 2B with 5,000 curated instruction pairs → GGUF Q4_K_M quantization → llama.cpp inference → structured triage output. All code open source. All benchmarks reproducible.

### 4. Innovation / Wow (Judging: 20%)

**Dimension:** One standout, memorable element.

**Our answer:** The isiZulu capability. An LLM that understands "Umguli unomkhuhlane, ikhanda elibuhlungu, nomzimba ofudumele" and responds with structured clinical guidance in isiZulu. This is not a translation wrapper — the model was fine-tuned on medical isiZulu data. Judges will remember this.

### 5. Presentation (Judging: 20%)

**Dimension:** Clear narrative, confident demo, good Q&A.

**Our answer:** Five-part demo: problem → English triage → isiZulu triage → architecture → impact. Under 2 minutes. Shows real hardware, real latency numbers, real language capability. No slides.

## Winning Formula Applied

| Formula Point | Application |
|---------------|-------------|
| Read rubric before problem statement | ✅ ADTC scoring: 50% accuracy, 30% perf, 20% efficiency. Designed model to maximize accuracy while fitting thermal/CPU budget |
| Pick matching hackathon type | ✅ Laptop LLM challenge + Healthcare domain = natural fit |
| Team = agentic pipeline | ✅ Kilo/Ollama/MCP fill skill gaps; user records video |
| Pre-set dev environment | ✅ Repo scaffolded, training pipeline ready, model selected |
| Working skeleton in first 25% | ✅ Submission skeleton complete before Gate 1 |
| Write demo script before code | ✅ Script written in docs/demo-script.md |
| Engage sponsors mid-build | ✅ Future Africa, Nduzi Foundation — will reach out with specific questions |
| Lock code at T-4h | ✅ Feature freeze before submission |
| Pitch problem harder than solution | ✅ Problem framed first in all communications |
