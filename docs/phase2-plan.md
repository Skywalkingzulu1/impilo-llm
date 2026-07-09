# Phase 2: Plan — Impilo Health LLM

## Spec

**Project:** Impilo Health LLM
**Domain:** Healthcare & Medical
**Target:** ADTC Standard Laptop (8 GB RAM, integrated graphics)
**Submission Date:** August 24, 2026 (Gate 1)
**Prize Target:** Grand Prize ($8,000) + Best African Use Case ($1,500) + Best Localisation ($1,500)

## One Core Feature

> Offline structured triage guidance in isiZulu and English, delivered by a quantized LLM on 8 GB RAM commodity laptops.

## Architecture Diagram

```
┌────────────────────────────────────────────────────────┐
│                   Training Pipeline                       │
│                                                          │
│  Base Model ──► QLoRA Fine-Tune ──► GGUF Quantization   │
│  (Gemma 2B)      (Healthcare+Zulu)     (Q4_K_M)         │
│                                                          │
└──────────────────────────┬───────────────────────────────┘
                           │
                           ▼
┌────────────────────────────────────────────────────────┐
│               Inference (llama.cpp)                      │
│                                                          │
│  Impilo-Health-2B-Q4_K_M.gguf ──► Structured Response   │
│  (~1.5 GB, 3.2 GB RAM, 18 tok/s)   (Triage Guidance)   │
│                                                          │
└────────────────────────────────────────────────────────┘
```

## Directory Tree

```
impilo-llm/
├── metadata.json           ← Team, model, domain, test prompts
├── download_model.sh       ← Downloads GGUF weights
├── REPORT.md               ← Technical writeup (judges read)
├── README.md               ← Project README
├── .gitignore              ← Excludes *.gguf, model/
├── LICENSE                 ← GPL-3.0
├── model/                  ← Weights downloaded here (gitignored)
├── docs/
│   ├── architecture.md     ← System architecture
│   ├── dataset.md          ← Dataset strategy
│   ├── benchmarks.md       ← Performance benchmarks
│   ├── demo-script.md      ← Demo video script
│   ├── phase1-ideate.md    ← Ideation document
│   └── phase2-plan.md      ← This plan
├── training/
│   ├── requirements.txt    ← Python dependencies
│   ├── config.yaml         ← Hyperparameter config
│   ├── prepare_dataset.py  ← Dataset preparation
│   └── train.py            ← QLoRA fine-tuning
├── evaluation/
│   ├── evaluate.py         ← Accuracy + perf benchmarks
│   └── test_prompts.json   ← Evaluation prompts
└── pipeline/
    ├── quantize.sh         ← GGUF quantization
    └── deploy.sh           ← Deployment verification
```

## Role Split

| Role | Who | What |
|------|-----|------|
| ML Engineer | Kilo subagent | QLoRA fine-tuning, model export |
| Backend | User + Kilo | Dataset curation, isiZulu validation |
| Frontend | Kilo subagent | Integration with Doctor on Wheels |
| QA | Ollama subagent | Test prompts, accuracy validation |
| Presenter | User | Demo video, live Q&A |
| Orchestrator | Kilo | Coordinates all agents, manages pipeline |

## Definition of Done

- [x] metadata.json complete with test prompts
- [x] download_model.sh downloads valid GGUF
- [x] REPORT.md written with all 9 sections
- [x] Training pipeline scripts ready
- [x] Evaluation scripts ready
- [ ] Model fine-tuned and quantized ✅ (requires GPU)
- [ ] Benchmarks measured on target hardware
- [ ] Demo video recorded (user)
- [ ] Devpost submission complete

## Timeline

| Date | Milestone |
|------|-----------|
| Jul 9 | Repo scaffolded, all docs written |
| Jul 10–14 | Submit ClinicFlow (Slack hackathon) |
| Jul 15–25 | Fine-tune model on T4/Colab |
| Jul 25–Aug 5 | Quantization + profiling on target hardware |
| Aug 5–15 | Benchmarking, optimization, iteration |
| Aug 15–20 | Devpost writeup, demo video |
| Aug 20–23 | Rehearse, verify links, freeze |
| Aug 24 | Submit Gate 1 (≥30 min early) |
