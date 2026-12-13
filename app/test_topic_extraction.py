
from advanced_rag_pipeline import (
    initialize_advanced_knowledge_base,
    retrieve_advanced_context
)

from llm import generate_answer


question = "List every topic and subtopic under UNIT-IV and UNIT-V of Evolutionary Computing."

index, chunks = initialize_advanced_knowledge_base("sample.pdf")

results = retrieve_advanced_context(
    question,
    index,
    chunks,
    candidate_count=15,
    final_count=5
)

context = ""

for result in results:
    context += (
        f"\nSource Page: {result['page']}\n"
        f"{result['text']}\n"
        "--------------------\n"
    )

answer = generate_answer(question, context)

print("\n========== TOPIC EXTRACTION ==========")
print(answer)
