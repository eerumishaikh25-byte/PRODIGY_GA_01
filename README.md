
# MysteryGPT – AI Mystery Story Generator

## About the Project

MysteryGPT is an AI-powered mystery and detective story
generator developed as part of the Prodigy Infotech
Generative AI Internship.

It uses GPT-2, fine-tuned on a custom collection of
original mystery and detective stories.

## Features

- Custom mystery story dataset
- GPT-2 fine-tuning
- AI-generated story continuations
- Adjustable text generation settings
- Streamlit web interface
- Story download functionality

## Technologies Used

- Python 3.11
- GPT-2
- PyTorch
- Hugging Face Transformers
- Streamlit
- Git and GitHub

## Project Structure

PRODIGY_GA_01/
├── data/
│   └── train.txt
├── train.py
├── generate.py
├── app.py
├── requirements.txt
└── .gitignore

## Installation

Create and activate a virtual environment:

python -m venv .venv

Install the dependencies:

python -m pip install -r requirements.txt

## Training

Run:

python train.py

The trained model is saved locally in mystery_gpt2/.

## Run Story Generation

python generate.py

## Run the Web Application

python -m streamlit run app.py

Note: The model must be trained locally before
running the generation script or application.

## Internship

Organization: Prodigy Infotech

Track: Generative AI

Task: PRODIGY_GA_01

## Project Status

Educational project under development.

