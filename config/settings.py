# everything currently scattered at top of both files
import os
from dotenv import load_dotenv

load_dotenv()

# LLM
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
MODEL = "gpt-4o"

# RAG
EMBEDDING_MODEL = "text-embedding-3-small"
CHROMA_PATH = "./chroma_db"
COLLECTION_NAME = "ril_annual_report"
PDF_PATH = "RIL-Integrated-Annual-Report-2024-25.pdf"
CHUNK_THRESHOLD_TYPE = "percentile"
CHUNK_THRESHOLD_AMOUNT = 95
MIN_CHUNK_LENGTH = 100
HYBRID_K = 3
BATCH_SIZE = 50

# Security
ENCRYPTION_KEY = os.getenv("ENCRYPTION_KEY")

# Graph
THREAD_ID = "2"

# Checkpointing
CHECKPOINT_DB = "checkpoints.db"

# Hashing
HASH_FILE = "chroma_db/doc_hashes.json"