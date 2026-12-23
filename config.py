import os
from dotenv import load_dotenv

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
GROQ_MODEL="openai/gpt-oss-20b"

DATA_DIR = "DATA"
STORE_DIR = "vectors_store"
STORAGE_DIR = STORE_DIR

EMBEDDING_MODEL = "all-MiniLM-L6-v2"

CHUNK_SIZE = 100
CHUNK_OVERLAP = 20
TOP_K = 3