# Gemini Embeddings Test

A small Python project to learn how text embeddings work using the Google Gemini API.

An embedding is a list of numbers (a vector) that represents the meaning of a text. Texts with similar meaning produce similar vectors, which is the base for semantic search, recommendations and RAG (retrieval-augmented generation) systems.

## What it does

- Loads the API key from a `.env` file (never hardcoded)
- Creates a `google.genai` client
- Embeds a sample text with the `models/gemini-embedding-001` model
- Prints the first 10 values of the resulting embedding vector

## Requirements

- Python 3.10+
- A Google account (to get a free API key)

## 1. Get your Google API key

1. Go to [Google AI Studio](https://aistudio.google.com/apikey)
2. Sign in with your Google account
3. Click **Create API key**
4. Copy the key. You will paste it in the `.env` file below

Keep this key private: never upload it to GitHub or share it.

## 2. Setup

1. Clone the repo and enter the folder:

```bash
git clone git@github.com:Thattus/gemini-embeddings-test.git
cd gemini-embeddings-test
```

2. Create and activate a virtual environment:

   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Create a .env file in the project root with your key:

   ```bash
   GOOGLE_API_KEY=your_api_key_here
   ```

## 3. Run it
   ```bash
   python api_test.py
   ```

You should see the first 10 values of the embedding vector printed
in the terminal.

## What I learned
- How to call the Gemini API from Python with google-genai
- How to keep secrets out of the code using .env and .gitignore
- What an embedding vector looks like in practice