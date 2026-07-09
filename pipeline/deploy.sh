#!/bin/bash
# deploy.sh — Download model, install dependencies, verify

set -euo pipefail

echo "=== Impilo Health LLM — Deployment ==="

# 1. Download model weights
echo "[1/4] Downloading model weights..."
bash download_model.sh

# 2. Verify model file
echo "[2/4] Verifying model..."
if [ -f "model/impilo-health-2b-q4_k_m.gguf" ]; then
    FILESIZE=$(stat -c%s "model/impilo-health-2b-q4_k_m.gguf" 2>/dev/null || stat -f%z "model/impilo-health-2b-q4_k_m.gguf" 2>/dev/null)
    echo "  Size: $(numfmt --to=iec $FILESIZE)"
else
    echo "[ERROR] Model file not found!"
    exit 1
fi

# 3. Check if llama.cpp is available
echo "[3/4] Checking runtime..."
if command -v llama-cli &> /dev/null; then
    echo "  llama-cli found"
elif command -v ollama &> /dev/null; then
    echo "  ollama found (use 'ollama import' for GGUF)"
else
    echo "  [WARN] Neither llama-cli nor ollama found."
    echo "  Install llama.cpp: https://github.com/ggerganov/llama.cpp"
fi

# 4. Quick smoke test
echo "[4/4] Running smoke test..."
LLAMA_BIN=$(command -v llama-cli || echo "")
if [ -n "$LLAMA_BIN" ]; then
    "$LLAMA_BIN" -m "model/impilo-health-2b-q4_k_m.gguf" \
        -p "What is the first step when a patient presents with chest pain?" \
        -n 50 --no-display-prompt 2>/dev/null || echo "  [WARN] Smoke test failed (runtime may need setup)"
fi

echo "=== Deployment complete ==="
echo ""
echo "Quick test:"
echo "  echo 'What is malaria?' | llama-cli -m model/impilo-health-2b-q4_k_m.gguf -n 128"
