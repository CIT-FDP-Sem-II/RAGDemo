from dotenv import load_dotenv
import os

load_dotenv()

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

if not GOOGLE_API_KEY:
    raise ValueError("GOOGLE_API_KEY is not configured")

GENERATION_MODEL = "gemini-3.5-flash-lite"

EMBEDDING_MODEL = "gemini-embedding-2"

CHROMA_PATH = "./chroma_db"

COLLECTION_NAME = "technical_docs"

DOCUMENT_PATH = "./documents"