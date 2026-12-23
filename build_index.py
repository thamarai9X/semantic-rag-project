# build_index.py - runs STEPS 1-4: ingest -> chunk -> embed -> store
from config import DATA_DIR, STORE_DIR, CHUNK_SIZE, CHUNK_OVERLAP
from ingest import load_documents
from chunker import chunk_documents
from embedder import embed_texts
from vector_store import save_store


def main():
    documents = load_documents(DATA_DIR)
    if not documents:
        print(f"No .txt, .md or .pdf files found in '{DATA_DIR}/'")
        return
    chunks = chunk_documents(documents, CHUNK_SIZE, CHUNK_OVERLAP)
    texts = [chunk["text"] for chunk in chunks]
    vectors = embed_texts(texts)
    print(f"Embeddings shape: {vectors.shape}")
    save_store(STORE_DIR, chunks, vectors)
    print("Index built! Now run: python ask.py")


if __name__ == "__main__":
    main()