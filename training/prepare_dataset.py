#!/usr/bin/env python3
"""prepare_dataset.py — Download and prepare Impilo Health LLM training data"""

import json
import os
import argparse
from datasets import load_dataset
from sklearn.model_selection import train_test_split


def prepare_mmlu_medical(output_dir):
    """Extract medical subset from MMLU"""
    dataset = load_dataset("mmlu", "medical_genetics", split="test")
    records = []
    for item in dataset:
        records.append({
            "instruction": f"Answer the following medical question.",
            "input": item["question"],
            "output": item["choices"][item["answer"]]
        })
    return records


def prepare_medqa(output_dir):
    """Process MedQA dataset"""
    dataset = load_dataset("bigbio/med_qa", split="train")
    records = []
    for item in dataset:
        records.append({
            "instruction": "Answer this clinical reasoning question.",
            "input": item["question"],
            "output": item["answer"]
        })
    return records


def prepare_who_guidelines(output_dir):
    """Process WHO Africa primary care protocols"""
    dataset = load_dataset("who_primary_care", split="train")
    records = []
    for item in dataset:
        records.append({
            "instruction": "Provide clinical guidance based on WHO Africa protocols.",
            "input": item["scenario"],
            "output": item["guidance"]
        })
    return records


def prepare_sa_medicines(output_dir):
    """Process SA Essential Medicines List"""
    records = [
        {
            "instruction": "What is this medication used for?",
            "input": "Paracetamol",
            "output": "Analgesic and antipyretic. Used for mild to moderate pain and fever. Available as 500mg tablet, 120mg/5ml syrup. Common brand: Panado."
        },
        {
            "instruction": "What is this medication used for?",
            "input": "Amoxicillin",
            "output": "Broad-spectrum penicillin antibiotic. Used for respiratory tract infections, otitis media, urinary tract infections. Dosage: 250-500mg three times daily for 5-7 days."
        },
    ]
    # Extended list would cover SA Essential Medicines List formulary
    return records


def prepare_zulu_medical(output_dir):
    """Curated isiZulu medical QA pairs"""
    records = [
        {
            "instruction": "Umguli uphethwe yini?",
            "input": "Umguli unomkhuhlane, ikhanda elibuhlungu, nomzimba ofudumele.",
            "output": "Umguli kungenzeka unomkhuhlane noma i-influenza. Okufanele kwenziwe:\n1. Mtshele ukuthi aphumule futhi anathe uketshezi oluningi\n2. I-paracetamol ingamsiza ukwehlisa umkhuhlane nobuhlungu bekhanda\n3. Uma izimpawu zingathuthuki emva kwezinsuku ezi-3, kufanele abheke udokotela\n4. Ubungozi: uma enokuphefumula kanzima noma ekhohlwa, mletha emtholampilo ngokushesha"
        },
        {
            "instruction": "What is a danger sign in pregnancy?",
            "input": "A pregnant patient reports severe headache, blurred vision, and swelling in the hands and face.",
            "output": "URGENT: These symptoms may indicate pre-eclampsia, a serious pregnancy complication.\nSteps:\n1. Check blood pressure immediately\n2. If BP > 140/90, refer urgently to maternity facility\n3. Patient should not be left alone\n4. Arrange transport — do not wait for symptoms to worsen\nDanger signs in pregnancy: severe headache, visual changes, facial/hand swelling, epigastric pain, reduced fetal movements."
        },
        {
            "instruction": "Iyini i-TB futhi ibangelwa yini?",
            "input": "",
            "output": "I-TB (Isifo sofuba) yisifo esibangelwa amagciwane (Mycobacterium tuberculosis). Sithinta kakhulu amaphaphu kodwa singathinta eminye imithimba. Isakazeka ngomoya lapho umuntu one-TB ekhwehlela noma ethimula. Izimpawu: ukukhwehlela okungapheli (amaviki angaphezu kwama-3), ukwehla komzimba, ukujuluka ebusuku, umkhuhlane, nokugula isifuba."
        },
    ]
    return records


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output_dir", default="data/")
    parser.add_argument("--include_mmlu_medical", action="store_true")
    parser.add_argument("--include_medqa", action="store_true")
    parser.add_argument("--include_who_africa", action="store_true")
    parser.add_argument("--include_sa_medicines", action="store_true")
    parser.add_argument("--include_zulu_medical", action="store_true")
    parser.add_argument("--val_split", type=float, default=0.1)
    args = parser.parse_args()

    os.makedirs(args.output_dir, exist_ok=True)

    all_records = []

    print("[INFO] Preparing datasets...")

    if args.include_mmlu_medical:
        records = prepare_mmlu_medical(args.output_dir)
        all_records.extend(records)
        print(f"  MMLU Medical: {len(records)} records")

    if args.include_medqa:
        records = prepare_medqa(args.output_dir)
        all_records.extend(records)
        print(f"  MedQA: {len(records)} records")

    if args.include_who_africa:
        records = prepare_who_guidelines(args.output_dir)
        all_records.extend(records)
        print(f"  WHO Guidelines: {len(records)} records")

    if args.include_sa_medicines:
        records = prepare_sa_medicines(args.output_dir)
        all_records.extend(records)
        print(f"  SA Medicines: {len(records)} records")

    if args.include_zulu_medical:
        records = prepare_zulu_medical(args.output_dir)
        all_records.extend(records)
        print(f"  isiZulu Medical: {len(records)} records")

    print(f"\n[INFO] Total records: {len(all_records)}")

    train, val = train_test_split(all_records, test_size=args.val_split, random_state=42)

    with open(os.path.join(args.output_dir, "train.jsonl"), "w") as f:
        for r in train:
            f.write(json.dumps(r) + "\n")

    with open(os.path.join(args.output_dir, "val.jsonl"), "w") as f:
        for r in val:
            f.write(json.dumps(r) + "\n")

    print(f"[OK] Train: {len(train)} records → {args.output_dir}/train.jsonl")
    print(f"[OK] Val: {len(val)} records → {args.output_dir}/val.jsonl")


if __name__ == "__main__":
    main()
