
from rag_pipeline import initialize_knowledge_base, retrieve_context
from llm import generate_answer


# 1. Load the PDF and build the knowledge base
index, chunks = initialize_knowledge_base("sample.pdf")


# 2. Ask a question
question = "Which topics are covered under Evolutionary Algorithms?"

print("\nQUESTION:", question)


# 3. Retrieve relevant document sections
results = retrieve_context(
    question,
    index,
    chunks,
    top_k=8
)


# 4. Prepare context for Gemini
context = ""

for result in results:
    context += (
        f"\nSource Page: {result['page']}\n"
        f"{result['text']}\n"
        "--------------------\n"
    )


# 5. Generate the answer
print("\nGenerating answer using Gemini...")

answer = generate_answer(question, context)


# 6. Display the answer
print("\n========== FINAL ANSWER ==========")
print(answer)
print("==================================")
