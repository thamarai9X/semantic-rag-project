import os
import json
import numpy as np


def save_store(store_dir, chunks, vectors):
    os.makedirs(store_dir, exist_ok=True)

    chunks_path = os.path.join(store_dir, "chunks.json")
    vectors_path = os.path.join(store_dir, "vectors.npy")

    with open(chunks_path, "w", encoding="utf-8") as file:
        json.dump(chunks, file, indent=2, ensure_ascii=False)

    np.save(vectors_path, vectors)

    print(f"Saved {len(chunks)} chunks to {store_dir}")


def load_store(store_dir):
    chunks_path = os.path.join(store_dir, "chunks.json")
    vectors_path = os.path.join(store_dir, "vectors.npy")

    with open(chunks_path, "r", encoding="utf-8") as file:
        chunks = json.load(file)

    vectors = np.load(vectors_path)

    return chunks, vectors