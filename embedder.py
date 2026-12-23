# embedder.py - STEP 3: Semantic Embeddings using FastEmbed

import numpy as np
from fastembed import TextEmbedding

# Load local embedding model
EMBEDDING_MODEL = "BAAI/bge-small-en-v1.5"

print(f"Loading embedding model: {EMBEDDING_MODEL}")

model = TextEmbedding(model_name=EMBEDDING_MODEL)


def embed_texts(texts):
    """Convert document text into numerical vectors."""

    if not texts:
        raise ValueError("No text provided for embedding")

    vectors = list(model.embed(texts))

    vectors = np.array(vectors, dtype="float32")

    # Normalize vectors for cosine similarity
    norms = np.linalg.norm(vectors, axis=1, keepdims=True)
    vectors = vectors / np.maximum(norms, 1e-12)

    return vectors


def embed_query(query):
    """Convert a user question into a vector."""

    return embed_texts([query])[0]