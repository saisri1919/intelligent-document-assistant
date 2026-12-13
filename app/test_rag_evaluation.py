
from pathlib import Path
import sys

# Import project modules
APP_FOLDER = Path(__file__).resolve().parent
sys.path.insert(0, str(APP_FOLDER))

from advanced_rag_pipeline import (
    initialize_advanced_knowledge_base,
    retrieve_advanced_context
)


PDF_PATH = Path(__file__).resolve().parent.parent / "sample.pdf"

# Evaluation questions with expected source pages.
# These are initial test cases; verify expected pages
# against the actual syllabus before treating them as ground truth.

TEST_CASES = [
    {
        "question": "What are the topics covered under Evolutionary Algorithms?",
        "expected_pages": [223, 224]
    },
    {
        "question": "Explain Multiobjective Evolutionary Algorithms.",
        "expected_pages": [224]
    },
    {
        "question": "What are the topics covered under Constraint Handling?",
        "expected_pages": [224]
    },
    {
        "question": "What is Hybridization with Other Techniques?",
        "expected_pages": [224]
    },
    {
        "question": "What are the topics covered under Interactive Evolutionary Algorithms?",
        "expected_pages": [224]
    }
]


def evaluate():

    print("\nInitializing knowledge base...")

    index, chunks = initialize_advanced_knowledge_base(
        str(PDF_PATH)
    )

    print("\nStarting retrieval evaluation...")

    total_hits = 0
    total_reciprocal_rank = 0

    for number, test in enumerate(TEST_CASES, start=1):

        question = test["question"]
        expected_pages = test["expected_pages"]

        print("\n" + "=" * 65)
        print(f"TEST {number}: {question}")
        print("=" * 65)

        results = retrieve_advanced_context(
            question,
            index,
            chunks,
            candidate_count=15,
            final_count=5
        )

        retrieved_pages = [
            result["page"] for result in results
        ]

        print("\nRetrieved pages:", retrieved_pages)
        print("Expected pages:", expected_pages)

        # Recall@5: whether any relevant page was retrieved
        hit = any(
            page in expected_pages
            for page in retrieved_pages
        )

        if hit:
            total_hits += 1

            # Reciprocal rank of the first relevant result
            for rank, page in enumerate(retrieved_pages, start=1):
                if page in expected_pages:
                    total_reciprocal_rank += 1 / rank
                    break

            print("Result: RELEVANT PAGE FOUND")
        else:
            print("Result: RELEVANT PAGE NOT FOUND")

        for rank, result in enumerate(results, start=1):
            print(
                f"Rank {rank} | "
                f"Page {result['page']} | "
                f"Score {result['rerank_score']:.4f}"
            )

    total = len(TEST_CASES)

    recall_at_5 = total_hits / total
    mrr = total_reciprocal_rank / total

    print("\n" + "=" * 65)
    print("FINAL EVALUATION RESULTS")
    print("=" * 65)

    print(f"Total test questions: {total}")
    print(f"Relevant page found: {total_hits}/{total}")
    print(f"Recall@5: {recall_at_5:.2%}")
    print(f"MRR: {mrr:.4f}")


if __name__ == "__main__":
    evaluate()
