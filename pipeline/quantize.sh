#!/bin/bash
# quantize.sh — Convert fine-tuned model to GGUF Q4_K_M

set -euo pipefail

MODEL_DIR="training/output/impilo-health-2b"
OUTPUT_DIR="model"
OUTPUT_FILE="impilo-health-2b-q4_k_m.gguf"
LLAMA_CPP_DIR="third_party/llama.cpp"

if [ ! -d "$LLAMA_CPP_DIR" ]; then
    echo "[INFO] Cloning llama.cpp..."
    git clone --depth 1 https://github.com/ggerganov/llama.cpp.git "$LLAMA_CPP_DIR"
    cd "$LLAMA_CPP_DIR"
    make -j4
    cd -
fi

echo "[INFO] Converting HuggingFace model to FP16 GGUF..."
python "$LLAMA_CPP_DIR/convert.py" \
    "$MODEL_DIR" \
    --outfile "$OUTPUT_DIR/impilo-health-2b-fp16.gguf" \
    --outtype f16

echo "[INFO] Quantizing to Q4_K_M..."
"$LLAMA_CPP_DIR/quantize" \
    "$OUTPUT_DIR/impilo-health-2b-fp16.gguf" \
    "$OUTPUT_DIR/$OUTPUT_FILE" \
    q4_k_m

echo "[INFO] Cleaning up intermediate files..."
rm -f "$OUTPUT_DIR/impilo-health-2b-fp16.gguf"

echo "[OK] Quantization complete: $OUTPUT_DIR/$OUTPUT_FILE"
ls -lh "$OUTPUT_DIR/$OUTPUT_FILE"
