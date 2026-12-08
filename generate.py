
import torch
from transformers import AutoTokenizer, AutoModelForCausalLM

MODEL_PATH = "mystery_gpt2"

print("\n================================")
print("       MYSTERY GPT-2")
print("================================")

print("\nLoading trained model...")

tokenizer = AutoTokenizer.from_pretrained(MODEL_PATH)
model = AutoModelForCausalLM.from_pretrained(MODEL_PATH)

device = "cuda" if torch.cuda.is_available() else "cpu"
model.to(device)
model.eval()

print("\nModel loaded successfully!")

while True:
    prompt = input(
        "\nEnter your story opening (or type 'exit' to quit):\n"
    ).strip()

    if prompt.lower() == "exit":
        print("Thank you for using Mystery GPT-2!")
        break

    if not prompt:
        print("Please enter a valid story opening.")
        continue

    inputs = tokenizer(
        prompt,
        return_tensors="pt"
    ).to(device)

    print("\nGenerating your mystery story...\n")

    with torch.no_grad():
        output = model.generate(
            **inputs,
            max_new_tokens=150,
            do_sample=True,
            temperature=0.70,
            top_k=50,
            top_p=0.90,
            repetition_penalty=1.15,
            no_repeat_ngram_size=3,
            pad_token_id=tokenizer.eos_token_id
        )

    continuation = tokenizer.decode(
        output[0][inputs["input_ids"].shape[1]:],
        skip_special_tokens=True
    )

    print("\n========== GENERATED STORY ==========\n")
    print(prompt + continuation)
    print("\n=====================================")
