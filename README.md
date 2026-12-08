# PRODIGY_GA_01 — MysteryGPT

A mystery and detective story generator built by fine-tuning GPT-2 on an original collection of short mystery stories.

## Files
- `data/train.txt`: training corpus
- `train.py`: fine-tunes GPT-2 and saves it to `mystery_gpt2`
- `generate.py`: command-line story generation
- `app.py`: Streamlit web interface

## Setup
Use Python 3.11 in a virtual environment.

```bash
python -m pip install -r requirements.txt
python train.py
python generate.py
python -m streamlit run app.py
```

Training runs on CPU if CUDA is unavailable and may take time. The supplied dataset is a small educational fine-tuning corpus, not a guarantee of perfect or publication-quality stories.
