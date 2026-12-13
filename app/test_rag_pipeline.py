
from rag_pipeline import initialize_knowledge_base, retrieve_context


# 1. Initialize the PDF knowledge base
index, chunks = initialize_knowledge_base("sample.pdf")


# 2. Ask a question
question = "Which topics are covered under Evolutionary Algorithms?"

print("\nQUESTION:", question)


# 3. Retrieve relevant context
results = retrieve_context(
    question,
    index,
    chunks,
    top_k=5
)


# 4. Display retrieved results
print("\n--- RETRIEVED CONTEXT ---")

for i, result in enumerate(results, start=1):
    print(f"\nResult {i}")
    print("Page:", result["page"])
    print("Similarity:", round(result["score"], 4))
    print("Text:", result["text"][:700])
    print("-" * 50)
