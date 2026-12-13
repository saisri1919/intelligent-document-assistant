
from advanced_rag_pipeline import (
    initialize_advanced_knowledge_base,
    retrieve_advanced_context
)

from llm import generate_answer


# 1. Initialize the advanced knowledge base
index, chunks = initialize_advanced_knowledge_base("sample.pdf")


# 2. Ask a question
question = "Which topics are covered under Evolutionary Algorithms?"

print("\nQUESTION:", question)


# 3. Retrieve and rerank relevant chunks
print("\nRetrieving and reranking context...")

results = retrieve_advanced_context(
    question,
    index,
    chunks,
    candidate_count=15,
    final_count=5
)


# 4. Prepare context for Gemini
context = ""

for result in results:
    context += (
        f"\nSource Page: {result['page']}\n"
        f"{result['text']}\n"
        "--------------------\n"
    )


# 5. Generate the final answer
print("\nGenerating answer using Gemini...")

answer = generate_answer(question, context)


# 6. Display results
print("\n========== ADVANCED RAG ANSWER ==========")

print(answer)

print("\n========== RETRIEVED SOURCES ==========")

for i, result in enumerate(results, start=1):
    print(
        f"Rank {i} | Page: {result['page']} "
        f"| Rerank score: {result['rerank_score']:.4f}"
    )

print("\n========== TEST COMPLETE ==========")
