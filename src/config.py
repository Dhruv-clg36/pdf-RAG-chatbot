
import os
from pathlib import Path
from dotenv import load_dotenv

# Project root directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Load environment variables
load_dotenv(BASE_DIR / ".env")

# Directories
# Use /tmp/data on Render free tier
DATA_DIR = Path(
    os.getenv("DATA_DIR", "/tmp/data" if os.getenv("RENDER") else BASE_DIR / "data")
)

PDF_DIRECTORY = DATA_DIR
VECTOR_STORE_DIRECTORY = DATA_DIR / "vector_store"

# Create directories
PDF_DIRECTORY.mkdir(parents=True, exist_ok=True)
VECTOR_STORE_DIRECTORY.mkdir(parents=True, exist_ok=True)

# Groq configuration
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

LLM_MODEL = "openai/gpt-oss-120b"

# Embedding configuration
EMBEDDING_MODEL = "all-MiniLM-L6-v2"

# Text splitting configuration
CHUNK_SIZE = 1000
CHUNK_OVERLAP = 100

# Retrieval configuration
TOP_K = 3
MIN_SCORE = 0.1

# ChromaDB configuration
COLLECTION_NAME = "pdf_documents"
