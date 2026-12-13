
from pdf_extractor import extract_text
from chunker import chunk_text
from embedder import model, generate_embeddings
from vector_store import build_index, search_chunks
from reranker import rerank_chunks


def initialize_advanced_knowledge_base(pdf_path):

    print("Reading PDF...")

    pages = extract_text(pdf_path)

    print("Creating smaller chunks...")

    chunks = chunk_text(
        pages,
        chunk_size=300,
        overlap=40
    )

    print("Generating embeddings...")

    embeddings = generate_embeddings(chunks)

    print("Building FAISS index...")

    index = build_index(embeddings)

    print("\nAdvanced knowledge base is ready!")

    return index, chunks


def retrieve_advanced_context(
    question,
    index,
    chunks,
    candidate_count=15,
    final_count=5
):

    # Stage 1: Retrieve candidate chunks using FAISS
    candidates = search_chunks(
        question,
        model,
        index,
        chunks,
        top_k=candidate_count
    )

    # Stage 2: Rerank candidates using cross-encoder
    results = rerank_chunks(
        question,
        candidates,
        top_k=final_count
    )

    return results
