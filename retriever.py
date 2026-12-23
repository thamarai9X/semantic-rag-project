# retriever.py - STEPS 5-7: Query -> Retrieve -> Top-K
import numpy as np

from embedder import embed_query


def cosine_similarity(matrix, vector):
    dot = matrix @ vector
    norms = np.linalg.norm(matrix, axis=1) * np.linalg.norm(vector)
    return dot / norms


def retrieve(query, chunks, vectors, top_k):
    query_vector = embed_query(query)
    scores = cosine_similarity(vectors, query_vector)
    top_indices = np.argsort(scores)[::-1][:top_k]
    results = []
    for i in top_indices:
        results.append({
            "score": float(scores[i]),
            "source": chunks[i]["source"],
            "text": chunks[i]["text"],
        })
    return results