import os
import torch
from datasets import Dataset
from transformers import (
    AutoTokenizer,
    AutoModelForCausalLM,
    Trainer,
    TrainingArguments,
    DataCollatorForLanguageModeling,
)

MODEL_NAME = "gpt2"
DATA_FILE = os.path.join("data", "train.txt")
OUTPUT_DIR = "mystery_gpt2"
BLOCK_SIZE = 128

def main():
    if not os.path.exists(DATA_FILE):
        raise FileNotFoundError(f"Dataset not found: {DATA_FILE}")

    with open(DATA_FILE, "r", encoding="utf-8") as f:
        text = f.read().strip()

    if len(text) < 1000:
        raise ValueError("Dataset looks too small. Check data/train.txt.")

    print("Loading GPT-2 tokenizer and model...")
    tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
    tokenizer.pad_token = tokenizer.eos_token

    model = AutoModelForCausalLM.from_pretrained(MODEL_NAME)
    model.config.pad_token_id = tokenizer.eos_token_id

    # Tokenize the complete corpus and split it into manageable blocks.
    encoded = tokenizer(text, add_special_tokens=False)["input_ids"]
    encoded.append(tokenizer.eos_token_id)

    examples = []
    for start in range(0, len(encoded), BLOCK_SIZE):
        chunk = encoded[start:start + BLOCK_SIZE]
        if len(chunk) >= 16:
            examples.append({"input_ids": chunk})

    if len(examples) < 2:
        raise ValueError("Not enough training tokens. Expand the dataset.")

    train_dataset = Dataset.from_list(examples)
    collator = DataCollatorForLanguageModeling(
        tokenizer=tokenizer,
        mlm=False
    )

    print(f"Training examples: {len(train_dataset)}")
    print(f"Device: {'CUDA' if torch.cuda.is_available() else 'CPU'}")

    args = TrainingArguments(
        output_dir="training_checkpoints",
        overwrite_output_dir=True,
        num_train_epochs=5,
        per_device_train_batch_size=1,
        gradient_accumulation_steps=4,
        learning_rate=3e-5,
        weight_decay=0.01,
        warmup_steps=5,
        logging_steps=5,
        save_strategy="epoch",
        save_total_limit=2,
        report_to="none",
        fp16=False,
        dataloader_num_workers=0,
        seed=42,
    )

    trainer = Trainer(
        model=model,
        args=args,
        train_dataset=train_dataset,
        data_collator=collator,
    )

    print("Starting fine-tuning. CPU training may take some time...")
    trainer.train()

    print("Saving improved model...")
    trainer.save_model(OUTPUT_DIR)
    tokenizer.save_pretrained(OUTPUT_DIR)

    print(f"\nTraining completed. Model saved to: {OUTPUT_DIR}")

if __name__ == "__main__":
    main()
