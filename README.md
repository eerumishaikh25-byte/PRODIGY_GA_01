MysteryGPT – AI Mystery & Detective Story Generator

MysteryGPT is an AI-powered mystery and detective story generator developed as part of the Prodigy Infotech Generative AI Internship.

The project uses a GPT-2 language model fine-tuned on a custom mystery and detective story dataset to generate creative story continuations through an interactive Streamlit web application.

## Application Preview

## Home Interface

![MysteryGPT Home Interface] (screenshots/mysterygpt-home.png)

## Generated Story

!["MysteryGPT Generated Story] (screenshots/mysterygpt-output.png)

## Features

- Custom mystery and detective story dataset
- GPT-2 model fine-tuning
- AI-generated story continuations
- Adjustable text generation settings
- Interactive Streamlit interface
- Generated story download functionality

## Technologies Used

- Python 3.11
- GPT-2
- PyTorch
- Hugging Face Transformers
- Streamlit
- Git and GitHub

## Project Structure

PRODIGY_GA_01/
│
├── data/
│   └── train.txt
│
├── screenshots/
│   ├── mysterygpt-home.png
│   └── mysterygpt-output.png
│
├── app.py
├── train.py
├── generate.py
├── requirements.txt
├── README.md
└── .gitignore

## Installation and Setup

1. Clone the repository

git clone https://github.com/eerumishaikh25-byte/PRODIGY_GA_01.git
cd PRODIGY_GA_01

2. Create a virtual environment

python -m venv .venv

3. Activate the environment

Windows PowerShell:

.\.venv\Scripts\Activate.ps1

4. Install dependencies

python -m pip install -r requirements.txt

## Model Training

Train the GPT-2 model using the custom dataset:

python train.py

The trained model is saved locally in the "mystery_gpt2/" directory.

Note: The trained model files are not included in this GitHub repository. Run the training script before using the application on a fresh installation.

## Run Story Generation

python generate.py

## Launch the Streamlit Application

python -m streamlit run app.py

Open the local URL displayed in your terminal to access MysteryGPT.

## Internship Details

- Organization: Prodigy Infotech
- Internship Track: Generative AI
- Task Code: PRODIGY_GA_01
- Project: MysteryGPT – AI Mystery & Detective Story Generator




## Project Status

Educational project under development.

