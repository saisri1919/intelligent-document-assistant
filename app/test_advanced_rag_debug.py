
from advanced_rag_pipeline import (
    initialize_advanced_knowledge_base,
    retrieve_advanced_context
)

question = "Which topics are covered under Evolutionary Algorithms?"

# Initialize the knowledge base
index, chunks = initialize_advanced_knowledge_base("sample.pdf")

# Retrieve and rerank
results = retrieve_advanced_context(
    question,
    index,
    chunks,
    candidate_count=15,
    final_count=5
)

# Display the COMPLETE text of every selected chunk
print("\n========== FULL RERANKED CONTEXT ==========")

for i, result in enumerate(results, start=1):
    print(f"\nRESULT {i}")
    print("Page:", result["page"])
    print("Rerank score:", round(result["rerank_score"], 4))
    print("\nFULL TEXT:")
    print(result["text"])
    print("\n" + "=" * 80)
