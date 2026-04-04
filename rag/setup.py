from rag.loader import load_pdf
from rag.chunker import chunk_documents
from rag.store import get_collection, store_chunks, is_document_changed, save_hash
from rag.retriever import HybridRetriever
from config.settings import PDF_PATH

def setup_rag():
    collection = get_collection()

    if not is_document_changed(PDF_PATH):
        print("Document unchanged — skipping setup")
        return collection

    print("Document changed or new — running setup...")
    pages = load_pdf(PDF_PATH)
    chunks = chunk_documents(pages)
    store_chunks(collection, chunks)
    save_hash(PDF_PATH, PDF_PATH)
    print("RAG setup complete")
    return collection