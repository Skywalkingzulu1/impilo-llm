# Dataset Strategy

## Sources

| Dataset | Size | Format | Purpose |
|---------|------|--------|---------|
| MMLU Medical Subset | 1,200 QA pairs | Multiple choice | Clinical knowledge alignment |
| MedQA (USMLE Step 2) | 1,500 QA pairs | Multiple choice | Clinical reasoning |
| WHO Primary Care Guidelines (Africa Region) | 800 instruction pairs | Structured | Region-specific protocols |
| South African Essential Medicines List | 300 instruction pairs | Structured | Local drug nomenclature |
| isiZulu Medical QA | 1,200 instruction pairs | Curated | Language-specific capability |

## Format

All training data is converted to a unified instruction format:

```json
{
  "instruction": "Triage this patient presentation.",
  "input": "45-year-old male, chest pain radiating to left arm, shortness of breath, nausea.",
  "output": "Urgency: Emergency\nSteps:\n1. Call for ambulance immediately\n2. Have patient sit upright\n3. Administer aspirin if available and no contraindications\n4. Monitor consciousness and breathing\n5. Prepare referral note with onset time and symptoms\nReferral: Immediately to emergency department"
}
```

## isiZulu Data Curation

Medical isiZulu translations are sourced from:
1. UKZN Department of isiZulu Studies — published medical terminology lists
2. South African Department of Health — patient information leaflets (isiZulu editions)
3. Professional medical translators — verified QA pairs
4. Reverse translation validation — English → isiZulu → English, checked for meaning preservation

## Dataset Preparation

```bash
python training/prepare_dataset.py \
  --output_dir data/ \
  --include_mmlu_medical \
  --include_medqa \
  --include_who_africa \
  --include_sa_medicines \
  --include_zulu_medical \
  --val_split 0.1
```
