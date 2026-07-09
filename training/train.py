#!/usr/bin/env python3
"""train.py — QLoRA fine-tuning for Impilo Health LLM"""

import os
import yaml
import torch
import argparse
from datasets import load_dataset
from transformers import (
    AutoTokenizer,
    AutoModelForCausalLM,
    BitsAndBytesConfig,
    TrainingArguments,
    Trainer,
    DataCollatorForLanguageModeling,
)
from peft import LoraConfig, get_peft_model, prepare_model_for_kbit_training


def load_config(config_path):
    with open(config_path) as f:
        return yaml.safe_load(f)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", default="config.yaml")
    parser.add_argument("--resume_from", default=None)
    args = parser.parse_args()

    cfg = load_config(args.config)
    os.makedirs(cfg["training"]["output_dir"], exist_ok=True)

    # Load tokenizer
    tokenizer = AutoTokenizer.from_pretrained(cfg["model"]["base_model_id"])
    tokenizer.pad_token = tokenizer.eos_token
    tokenizer.padding_side = "right"

    # 4-bit quantization config for QLoRA
    bnb_config = BitsAndBytesConfig(
        load_in_4bit=True,
        bnb_4bit_quant_type="nf4",
        bnb_4bit_compute_dtype=torch.bfloat16,
        bnb_4bit_use_double_quant=True,
    )

    # Load base model
    model = AutoModelForCausalLM.from_pretrained(
        cfg["model"]["base_model_id"],
        quantization_config=bnb_config,
        torch_dtype=torch.bfloat16,
        device_map="auto",
        attn_implementation=cfg["model"]["attn_implementation"],
    )

    model = prepare_model_for_kbit_training(model)
    model.config.use_cache = False

    # LoRA config
    lora_config = LoraConfig(
        r=cfg["qlora"]["r"],
        lora_alpha=cfg["qlora"]["lora_alpha"],
        target_modules=cfg["qlora"]["target_modules"],
        lora_dropout=cfg["qlora"]["lora_dropout"],
        bias=cfg["qlora"]["bias"],
        task_type=cfg["qlora"]["task_type"],
    )
    model = get_peft_model(model, lora_config)
    model.print_trainable_parameters()

    # Load datasets
    def format_prompt(example):
        prompt = f"### Instruction:\n{example['instruction']}\n\n### Input:\n{example['input']}\n\n### Response:\n{example['output']}"
        return {"text": prompt}

    train_dataset = load_dataset("json", data_files=cfg["data"]["train_file"], split="train")
    val_dataset = load_dataset("json", data_files=cfg["data"]["val_file"], split="train")

    train_dataset = train_dataset.map(format_prompt)
    val_dataset = val_dataset.map(format_prompt)

    def tokenize_fn(examples):
        return tokenizer(
            examples["text"],
            max_length=cfg["data"]["max_length"],
            padding=cfg["data"]["padding"],
            truncation=cfg["data"]["truncation"],
        )

    train_dataset = train_dataset.map(tokenize_fn, batched=True, remove_columns=["text"])
    val_dataset = val_dataset.map(tokenize_fn, batched=True, remove_columns=["text"])

    data_collator = DataCollatorForLanguageModeling(tokenizer=tokenizer, mlm=False)

    # Training args
    training_args = TrainingArguments(
        output_dir=cfg["training"]["output_dir"],
        per_device_train_batch_size=cfg["training"]["per_device_train_batch_size"],
        per_device_eval_batch_size=cfg["training"]["per_device_eval_batch_size"],
        gradient_accumulation_steps=cfg["training"]["gradient_accumulation_steps"],
        num_train_epochs=cfg["training"]["num_train_epochs"],
        learning_rate=cfg["training"]["learning_rate"],
        warmup_steps=cfg["training"]["warmup_steps"],
        logging_steps=cfg["training"]["logging_steps"],
        eval_steps=cfg["training"]["eval_steps"],
        save_steps=cfg["training"]["save_steps"],
        save_total_limit=cfg["training"]["save_total_limit"],
        load_best_model_at_end=cfg["training"]["load_best_model_at_end"],
        metric_for_best_model=cfg["training"]["metric_for_best_model"],
        fp16=cfg["training"]["fp16"],
        optim=cfg["training"]["optim"],
        lr_scheduler_type=cfg["training"]["lr_scheduler_type"],
        max_grad_norm=cfg["training"]["max_grad_norm"],
        evaluation_strategy="steps",
        report_to="none",
        push_to_hub=False,
    )

    trainer = Trainer(
        model=model,
        args=training_args,
        train_dataset=train_dataset,
        eval_dataset=val_dataset,
        data_collator=data_collator,
    )

    trainer.train(resume_from_checkpoint=args.resume_from)
    trainer.save_model()

    print(f"[OK] Training complete. Model saved to {cfg['training']['output_dir']}")


if __name__ == "__main__":
    main()
