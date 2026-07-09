# Impilo LLM — Architecture

## System Overview

```
┌─────────────────────────────────────────────────────┐
│                   User Interface                      │
│  (Doctors on Wheels Web App / llama.cpp CLI / API)   │
└──────────────────────┬──────────────────────────────┘
                       │
                       ▼
┌─────────────────────────────────────────────────────┐
│               Inference Engine (llama.cpp)            │
│                                                      │
│  ┌─────────────────────────────────────────────┐    │
│  │         Impilo-Health-2B-Q4_K_M.gguf         │    │
│  │  Quantized weights @ Q4_K_M (~1.5 GB)        │    │
│  │  Peak RAM: ~3.2 GB / 8 GB                    │    │
│  └─────────────────────────────────────────────┘    │
│                                                      │
│  ┌─────────────────────────────────────────────┐    │
│  │  Context Window: 2048 tokens                 │    │
│  │  Generation: temperature 0.3, top_p 0.9     │    │
│  └─────────────────────────────────────────────┘    │
└──────────────────────┬──────────────────────────────┘
                       │
                       ▼
┌─────────────────────────────────────────────────────┐
│              Output Processor                          │
│                                                      │
│  Structured Response Format:                          │
│  ┌─────────────────────────────────────────────┐    │
│  │ Urgency: [Routine | Urgent | Emergency]      │    │
│  │ Triage Steps: 1. ... 2. ... 3. ...          │    │
│  │ Referral: [None | Within 24h | Immediately] │    │
│  │ Patient Education: (in query language)       │    │
│  └─────────────────────────────────────────────┘    │
└─────────────────────────────────────────────────────┘
```

## Offline-Only Design

No external network calls during inference. The model loads entirely from local storage (SSD). `download_model.sh` runs once during setup; after that, the system operates with zero connectivity.

## Memory Map (8 GB System)

| Component | Memory |
|-----------|--------|
| OS (Ubuntu 22.04) | ~1.2 GB |
| Model weights (Q4_K_M) | ~1.5 GB |
| Runtime overhead (llama.cpp) | ~0.5 GB |
| Context buffer (2048 tok) | ~0.3 GB |
| **Total** | **~3.5 GB** |
| **Available headroom** | **~4.5 GB** |

## Thermal Budget

On the ADTC Standard Laptop (Intel i5-1135G7), sustained inference at 18 tok/s produces ~72°C core temperature — well below the 85°C thermal throttle threshold. No penalty incurred.
