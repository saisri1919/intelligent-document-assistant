
from pdf_extractor import extract_text
from chunker import chunk_text
from embedder import model, generate_embeddings
from vector_store import build_index, search_chunks


def initialize_knowledge_base(pdf_path):
    print("Reading PDF...")

    pages = extract_text(pdf_path)

    print("Creating chunks...")

    chunks = chunk_text(pages)

    print("Generating embeddings...")

    embeddings = generate_embeddings(chunks)

    print("Building vector index...")

    index = build_index(embeddings)

    print("\nKnowledge base is ready!")

    return index, chunks


def retrieve_context(question, index, chunks, top_k=5):
    results = search_chunks(
        question,
        model,
        index,
        chunks,
        top_k
    )

    return results
