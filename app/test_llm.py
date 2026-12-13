
from llm import generate_answer


# Sample question and context
question = "What is evolutionary computing?"

context = """
Evolutionary Computing is a field that uses
evolutionary algorithms to solve optimization problems.

Source: Page 223 of the document.
"""


# Generate an answer using Gemini
print("Sending question to Gemini...")

answer = generate_answer(question, context)

print("\n--- GEMINI RESPONSE ---")
print(answer)
