from langchain_experimental.text_splitter import SemanticChunker
from langchain_openai import OpenAIEmbeddings
from config.settings import (
    OPENAI_API_KEY, EMBEDDING_MODEL,
    CHUNK_THRESHOLD_TYPE, CHUNK_THRESHOLD_AMOUNT,
    MIN_CHUNK_LENGTH
)

def get_embeddings():
    return OpenAIEmbeddings(
        api_key=OPENAI_API_KEY,
        model=EMBEDDING_MODEL
    )

def chunk_documents(pages: list) -> list:
    embeddings = get_embeddings()
    chunker = SemanticChunker(
        embeddings,
        breakpoint_threshold_type=CHUNK_THRESHOLD_TYPE,
        breakpoint_threshold_amount=CHUNK_THRESHOLD_AMOUNT
    )

    print("Chunking document semantically...")
    chunks = chunker.split_documents(pages)

    # filter noise chunks
    chunks = [
        chunk for chunk in chunks
        if len(chunk.page_content.strip()) > MIN_CHUNK_LENGTH
        and not chunk.page_content.strip().isdigit()
    ]

    print(f"Total chunks after filtering: {len(chunks)}")
    return chunks