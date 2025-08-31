# 🎨 The Meme Studio

A clean, modern, and AI-powered meme generator built for the Viswam.ai Summer of AI 2025 internship. This application serves as a "Corpus Collection Engine" to gather valuable Indic language data in the form of meme captions.

## ✨ Features

- **Sleek & Minimalist UI:** A calm, professional interface built with a modern design aesthetic.
- **AI Idea Assistant:** Stuck for a caption? Get a witty suggestion from an integrated AI model.
- **Corpus Collection:** Every generated meme silently contributes to a valuable dataset of informal language.
- **Seamless Workflow:** A simple, three-step process to select, create, and download memes.

## 🚀 How to Run Locally

1.  **Clone the repository:**
    ```bash
    git clone <your-repo-url>
    cd <your-repo-name>
    ```

2.  **Create and activate a virtual environment:**
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows, use `venv\Scripts\activate`
    ```

3.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Set up your environment variables:**
    - Create a file named `.env`.
    - Add your Hugging Face API token to it: `HUGGINGFACE_TOKEN="hf_YourSecretToken"`

5.  **Run the Streamlit app:**
    ```bash
    streamlit run app.py
    ```