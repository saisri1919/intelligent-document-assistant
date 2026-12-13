
# System Architecture

## Intelligent Document Assistant (RAG)

The application uses a Retrieval-Augmented Generation architecture with two main workflows: document ingestion and question answering.

## 1. Document Ingestion Pipeline

```mermaid
flowchart TD
    A[PDF Upload] --> B[PyMuPDF Text Extraction]
    B --> C[Text Chunking]
    C --> D[Sentence Transformer Embeddings]
    D --> E[FAISS Vector Index]
    E --> F[Persistent Local Storage]
```

## 2. Question Answering Pipeline

```mermaid
flowchart TD
    A[User Question] --> B[Streamlit Frontend]
    B --> C[FastAPI Backend]
    C --> D[Conversation Context]
    D --> E[FAISS Similarity Search]
    E --> F[Candidate Chunks]
    F --> G[Cross-Encoder Reranking]
    G --> H[Relevant Context]
    H --> I[Google Gemini]
    I --> J[Generated Answer]
    J --> K[Source References]
    K --> B
```

## 3. Technology Components

| Layer | Technology |
|---|---|
| Frontend | Streamlit |
| Backend | FastAPI |
| PDF Processing | PyMuPDF |
| Embeddings | Sentence Transformers |
| Vector Search | FAISS |
| Reranking | Cross-Encoder |
| LLM | Google Gemini |
| Storage | Local file system |
