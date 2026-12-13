
from sentence_transformers import CrossEncoder


# Load a lightweight reranking model
reranker_model = CrossEncoder(
    "cross-encoder/ms-marco-MiniLM-L-6-v2",
    max_length=512
)


def rerank_chunks(question, chunks, top_k=5):

    # Prepare question and document pairs
    pairs = [
        [question, chunk["text"]]
        for chunk in chunks
    ]

    # Calculate relevance scores
    scores = reranker_model.predict(pairs)

    # Attach scores to chunks
    ranked_results = []

    for chunk, score in zip(chunks, scores):
        result = chunk.copy()
        result["rerank_score"] = float(score)
        ranked_results.append(result)

    # Sort from most relevant to least relevant
    ranked_results.sort(
        key=lambda item: item["rerank_score"],
        reverse=True
    )

    return ranked_results[:top_k]
