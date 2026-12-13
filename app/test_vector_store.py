
from pdf_extractor import extract_text
from chunker import chunk_text
from embedder import model, generate_embeddings
from vector_store import build_index, search_chunks


# 1. Extract PDF text
pages = extract_text("sample.pdf")

# 2. Create chunks
chunks = chunk_text(pages)

# 3. Generate embeddings
embeddings = generate_embeddings(chunks)

# 4. Build FAISS index
index = build_index(embeddings)

print("FAISS index created successfully!")
print("Total vectors:", index.ntotal)


# 5. Ask a question
question = "Which topics are covered under Evolutionary Algorithms?"
print("TEST QUESTION:", question)
# 6. Search for relevant chunks
results = search_chunks(
    question,
    model,
    index,
    chunks,
    top_k=5
)


# 7. Display results
print("\nQUESTION:", question)
print("\n--- SEARCH RESULTS ---")

for i, result in enumerate(results, start=1):
    print(f"\nResult {i}")
    print("Page:", result["page"])
    print("Similarity score:", round(result["score"], 4))
    print("Text:", result["text"])
    print("-" * 50)
