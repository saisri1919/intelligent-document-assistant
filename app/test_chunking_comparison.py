
from pdf_extractor import extract_text
from chunker import chunk_text
from embedder import model, generate_embeddings
from vector_store import build_index, search_chunks


# Read the PDF only once
pages = extract_text("sample.pdf")

question = "Which topics are covered under Evolutionary Algorithms?"


# EXPERIMENT 1: Original chunking
print("\n========== ORIGINAL CHUNKING ==========")

original_chunks = chunk_text(
    pages,
    chunk_size=500,
    overlap=50
)

original_embeddings = generate_embeddings(original_chunks)
original_index = build_index(original_embeddings)

original_results = search_chunks(
    question,
    model,
    original_index,
    original_chunks,
    top_k=8
)

print("Total chunks:", len(original_chunks))

for i, result in enumerate(original_results, start=1):
    print(
        f"\nResult {i} | Page: {result['page']} "
        f"| Score: {result['score']:.4f}"
    )
    print(result["text"][:400])


# EXPERIMENT 2: Smaller chunks
print("\n========== EXPERIMENTAL CHUNKING ==========")

new_chunks = chunk_text(
    pages,
    chunk_size=300,
    overlap=40
)

new_embeddings = generate_embeddings(new_chunks)
new_index = build_index(new_embeddings)

new_results = search_chunks(
    question,
    model,
    new_index,
    new_chunks,
    top_k=8
)

print("Total chunks:", len(new_chunks))

for i, result in enumerate(new_results, start=1):
    print(
        f"\nResult {i} | Page: {result['page']} "
        f"| Score: {result['score']:.4f}"
    )
    print(result["text"][:400])


print("\n========== COMPARISON COMPLETE ==========")
