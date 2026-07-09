#!/bin/bash
# download_model.sh — Impilo LLM weight downloader
# Downloads the Q4_K_M quantized GGUF model from Hugging Face
# Idempotent: safe to run multiple times

set -euo pipefail

MODEL_DIR="model"
MODEL_FILE="impilo-health-2b-q4_k_m.gguf"
MODEL_URL="https://huggingface.co/impilo-health/Impilo-Health-2B-GGUF/resolve/main/impilo-health-2b-q4_k_m.gguf"
EXPECTED_SIZE_MB=1536

mkdir -p "$MODEL_DIR"

if [ -f "$MODEL_DIR/$MODEL_FILE" ]; then
    ACTUAL_SIZE=$(du -m "$MODEL_DIR/$MODEL_FILE" | cut -f1)
    if [ "$ACTUAL_SIZE" -ge "$EXPECTED_SIZE_MB" ]; then
        echo "[OK] Model already exists at $MODEL_DIR/$MODEL_FILE ($ACTUAL_SIZE MB)"
        exit 0
    else
        echo "[WARN] Existing model is incomplete ($ACTUAL_SIZE MB), re-downloading..."
        rm -f "$MODEL_DIR/$MODEL_FILE"
    fi
fi

echo "[INFO] Downloading Impilo Health LLM ($MODEL_FILE)..."
echo "[INFO] Size: ~1.5 GB | Quantization: Q4_K_M | Runtime: llama.cpp"

if command -v curl &> /dev/null; then
    curl -L --progress-bar -o "$MODEL_DIR/$MODEL_FILE" "$MODEL_URL"
elif command -v wget &> /dev/null; then
    wget --progress=bar:force -O "$MODEL_DIR/$MODEL_FILE" "$MODEL_URL"
else
    echo "[ERROR] Neither curl nor wget found. Install one and retry."
    exit 1
fi

chmod 644 "$MODEL_DIR/$MODEL_FILE"
echo "[OK] Download complete: $MODEL_DIR/$MODEL_FILE"
ls -lh "$MODEL_DIR/$MODEL_FILE"
