import chromadb
import hashlib
import json
from config.settings import CHROMA_PATH, COLLECTION_NAME, BATCH_SIZE, HASH_FILE

def get_collection():
    db_client = chromadb.PersistentClient(path=CHROMA_PATH)
    return db_client.get_or_create_collection(
        name=COLLECTION_NAME,
        metadata={"hnsw:space": "cosine"}
    )

def get_file_hash(filepath: str) -> str:
    with open(filepath, "rb") as f:
        return hashlib.md5(f.read()).hexdigest()

def load_hashes() -> dict:
    try:
        with open(HASH_FILE, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return {}

def save_hash(filename: str, file_hash: str):
    hashes = load_hashes()
    hashes[filename] = file_hash
    with open(HASH_FILE, "w") as f:
        json.dump(hashes, f)

def store_chunks(collection, chunks: list):
    for i in range(0, len(chunks), BATCH_SIZE):
        batch = chunks[i:i + BATCH_SIZE]
        collection.add(
            documents=[chunk.page_content for chunk in batch],
            metadatas=[chunk.metadata for chunk in batch],
            ids=[f"chunk_{i + j}" for j, chunk in enumerate(batch)]
        )
        print(f"Stored chunks {i} to {i + len(batch)}")
    print(f"Total chunks in ChromaDB: {collection.count()}")

def is_document_changed(filepath: str) -> bool:
    current_hash = get_file_hash(filepath)
    stored_hashes = load_hashes()
    return stored_hashes.get(filepath) != current_hash