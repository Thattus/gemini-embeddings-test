# gemini-embeddings-test

Small Python test that generates text embeddings using the Google Gemini API.

## What it does

- Loads the API key from a `.env` file (never hardcoded)
- Creates a `google.genai` client
- Embeds a sample text with the `models/gemini-embedding-001` model
- Prints the first 10 values of the resulting embedding vector

## Requirements

- Python 3.10+
- A Google AI API key

## Setup

1. Create and activate a virtual environment:

   ```bash
   python -m venv .venv
   .venv\Scripts\activate

2. Install dependencies:

   ```bash
   pip install -r requirements.txt

3. Create a .env file in the project root:

   ```bash
   GOOGLE_API_KEY=your_api_key_here

