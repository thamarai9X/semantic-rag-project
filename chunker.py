# chunker.py - STEP 2: Chunking (cut long text into small, overlapping pieces)


def chunk_text(text, chunk_size, overlap):
    if overlap >= chunk_size:
        raise ValueError("overlap must be smaller than chunk_size")
    words = text.split()
    step = chunk_size - overlap
    chunks = []
    for start in range(0, len(words), step):
        piece = words[start:start + chunk_size]
        chunks.append(" ".join(piece))
        if start + chunk_size >= len(words):
            break
    return chunks


def chunk_documents(documents, chunk_size, overlap):
    all_chunks = []
    for doc in documents:
        pieces = chunk_text(doc["text"], chunk_size, overlap)
        for i, piece in enumerate(pieces):
            all_chunks.append({
                "id": f"{doc['source']}-{i}",
                "source": doc["source"],
                "text": piece,
            })
    print(f"Created {len(all_chunks)} chunks")
    return all_chunks