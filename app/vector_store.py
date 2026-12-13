
import faiss
import numpy as np


def build_index(embeddings):
    # Convert embeddings into FAISS-compatible format
    embeddings = np.asarray(
        embeddings,
        dtype=np.float32
    )

    # Get embedding dimensions
    dimension = embeddings.shape[1]

    # Create a similarity search index
    index = faiss.IndexFlatIP(dimension)

    # Add embeddings to the index
    index.add(embeddings)

    return index


def search_chunks(query, model, index, chunks, top_k=5):
    # Convert the question into an embedding
    query_embedding = model.encode(
        [query],
        convert_to_numpy=True,
        normalize_embeddings=True
    )

    query_embedding = np.asarray(
        query_embedding,
        dtype=np.float32
    )

    # Search for the most similar chunks
    scores, indices = index.search(
        query_embedding,
        min(top_k, index.ntotal)
    )

    results = []

    for score, idx in zip(scores[0], indices[0]):
        if idx == -1:
            continue

        results.append({
            "text": chunks[idx]["text"],
            "page": chunks[idx]["page"],
            "score": float(score)
        })

    return results
