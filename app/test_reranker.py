
from pdf_extractor import extract_text
from chunker import chunk_text
from embedder import model, generate_embeddings
from vector_store import build_index, search_chunks
from reranker import rerank_chunks


# 1. Read the PDF
pages = extract_text("sample.pdf")


# 2. Create smaller chunks
chunks = chunk_text(
    pages,
    chunk_size=300,
    overlap=40
)


# 3. Generate embeddings
embeddings = generate_embeddings(chunks)


# 4. Build FAISS index
index = build_index(embeddings)


# 5. Ask a question
question = "Which topics are covered under Evolutionary Algorithms?"


# 6. Retrieve 15 candidate chunks using FAISS
print("\nRetrieving candidate chunks...")

candidates = search_chunks(
    question,
    model,
    index,
    chunks,
    top_k=15
)


# 7. Display original FAISS ranking
print("\n========== FAISS RANKING ==========")

for i, result in enumerate(candidates, start=1):
    print(
        f"\nRank {i} | Page: {result['page']} "
        f"| Score: {result['score']:.4f}"
    )
    print(result["text"][:300])


# 8. Rerank the candidates
print("\nLoading reranker and calculating relevance...")

reranked_results = rerank_chunks(
    question,
    candidates,
    top_k=5
)


# 9. Display reranked results
print("\n========== RERANKED RESULTS ==========")

for i, result in enumerate(reranked_results, start=1):
    print(
        f"\nRank {i} | Page: {result['page']} "
        f"| Rerank score: {result['rerank_score']:.4f}"
    )
    print(result["text"][:500])


print("\n========== RERANKING TEST COMPLETE ==========")
