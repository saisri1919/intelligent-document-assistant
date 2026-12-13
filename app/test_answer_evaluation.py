
from pathlib import Path
import sys
import re

APP_FOLDER = Path(__file__).resolve().parent
PROJECT_ROOT = APP_FOLDER.parent

sys.path.insert(0, str(APP_FOLDER))

from advanced_rag_pipeline import (
    initialize_advanced_knowledge_base,
    retrieve_advanced_context
)

from llm import generate_answer

PDF_PATH = PROJECT_ROOT / "sample.pdf"

TEST_CASES = [
    {
        "question": "List all topics and subtopics under UNIT-IV and UNIT-V of Evolutionary Computing.",
        "expected_keywords": [
            "Evolutionary Algorithms",
            "Working with Evolutionary Algorithms",
            "Performance Measures",
            "Test Problems",
            "Example Applications",
            "Hybridization",
            "Memetic Algorithms",
            "Multiobjective Evolutionary Algorithms",
            "Dominance",
            "Pareto Optimality",
            "Constraint Handling",
            "Interactive Evolutionary Algorithms"
        ],
        "expected_pages": [224]
    },
    {
        "question": "Explain Hybridization with Other Techniques and its subtopics.",
        "expected_keywords": [
            "Memetic Algorithms",
            "Motivation",
            "Local Search",
            "Structure",
            "Adaptive Memetic Algorithms",
            "Design Issues"
        ],
        "expected_pages": [224]
    },
    {
        "question": "List the topics covered under Constraint Handling.",
        "expected_keywords": [
            "Two Main Types",
            "Approaches to Handling Constraints",
            "Graph Three-Colouring"
        ],
        "expected_pages": [224]
    }
]

def check_keywords(answer, expected_keywords):

    answer_lower = answer.lower()

    matched = [
        keyword
        for keyword in expected_keywords
        if keyword.lower() in answer_lower
    ]

    missing = [
        keyword
        for keyword in expected_keywords
        if keyword.lower() not in answer_lower
    ]

    score = len(matched) / len(expected_keywords)

    return score, matched, missing

def check_citations(answer, expected_pages):

    cited_pages = re.findall(
        r"(?:page|p\.?)\s*(\d+)",
        answer,
        re.IGNORECASE
    )

    cited_pages = [int(page) for page in cited_pages]

    valid = any(
        page in expected_pages
        for page in cited_pages
    )

    return cited_pages, valid

def evaluate():

    if not PDF_PATH.exists():
        print("PDF not found:", PDF_PATH)
        print("Update PDF_PATH to your actual syllabus PDF.")
        return

    print("Initializing knowledge base...")

    index, chunks = initialize_advanced_knowledge_base(
        str(PDF_PATH)
    )

    total_completeness = 0
    citation_hits = 0

    for number, test in enumerate(TEST_CASES, start=1):

        print("\n" + "=" * 65)
        print(f"TEST {number}")
        print("=" * 65)

        question = test["question"]

        print("\nQuestion:", question)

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
                f"\n[Source: Page {result['page']}]\n"
                f"{result['text']}\n"
            )

        answer = generate_answer(question, context)

        print("\nGENERATED ANSWER:\n")
        print(answer)

        completeness, matched, missing = check_keywords(
            answer,
            test["expected_keywords"]
        )

        cited_pages, citation_valid = check_citations(
            answer,
            test["expected_pages"]
        )

        total_completeness += completeness

        if citation_valid:
            citation_hits += 1

        print("\nEVALUATION:")
        print(f"Keyword completeness: {completeness:.2%}")
        print(f"Matched keywords: {matched}")
        print(f"Missing keywords: {missing}")
        print(f"Cited pages: {cited_pages}")
        print(f"Expected pages: {test['expected_pages']}")
        print(f"Citation check: {'PASS' if citation_valid else 'CHECK'}")

    count = len(TEST_CASES)

    print("\n" + "=" * 65)
    print("FINAL ANSWER EVALUATION")
    print("=" * 65)

    print(
        f"Average keyword completeness: "
        f"{total_completeness / count:.2%}"
    )

    print(
        f"Citation checks passed: "
        f"{citation_hits}/{count}"
    )

if __name__ == "__main__":
    evaluate()