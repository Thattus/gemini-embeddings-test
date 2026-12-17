from dotenv import load_dotenv
import os
import google.genai as genai

# Cargar variables desde el archivo .env
load_dotenv()

# Recuperar la API key desde la variable de entorno
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
if not GOOGLE_API_KEY:
    raise ValueError("No se encontró la API key en .env")

client = genai.Client(api_key=GOOGLE_API_KEY)

# Usar directamente el modelo de embeddings
model = "models/gemini-embedding-001"
text = "Welcome to Gemini Embedding Test"

response = client.models.embed_content(
    model=model,
    contents=text
)

print("Embeddings for the text (Google Gemini):")
if response.embeddings and response.embeddings[0].values:
    print(response.embeddings[0].values[:10])
else:
    raise ValueError("La respuesta no contiene valores de embedding")
