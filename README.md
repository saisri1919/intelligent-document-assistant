# Intelligent Document Assistant (RAG)

An AI-powered document question-answering system that allows users to upload PDF documents, ask natural-language questions, and receive context-aware answers with source page references.

Built using **Retrieval-Augmented Generation (RAG)**, FAISS vector search, Sentence Transformers, Cross-Encoder reranking, Google Gemini, FastAPI, and Streamlit.

## Features

- **PDF Processing:** Extracts text from uploaded PDF documents using PyMuPDF.
- **Text Chunking:** Splits extracted content into smaller overlapping chunks.
- **Semantic Embeddings:** Generates vector representations using Sentence Transformers.
- **Vector Search:** Uses FAISS for similarity-based document retrieval.
- **Reranking:** Improves retrieval relevance using a Cross-Encoder model.
- **LLM Integration:** Uses Google Gemini to generate answers grounded in retrieved document context.
- **Conversational Memory:** Supports contextual follow-up questions.
- **Source References:** Displays source document names and page numbers.
- **Multiple Documents:** Supports uploading and deleting PDF documents.
- **Persistent Storage:** Saves document indexes and metadata locally.
- **Interactive Interface:** Provides a Streamlit chat interface.
- **REST API:** Uses FastAPI for backend services.

## Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| PDF Extraction | PyMuPDF |
| Embedding Model | all-MiniLM-L6-v2 |
| Vector Database | FAISS |
| Reranking Model | cross-encoder/ms-marco-MiniLM-L-6-v2 |
| Large Language Model | Google Gemini |
| Backend | FastAPI |
| Frontend | Streamlit |
| API Server | Uvicorn |
| Environment Management | Python venv |

## System Architecture

For detailed architecture diagrams and workflows, see [ARCHITECTURE.md](ARCHITECTURE.md).

The application follows a Retrieval-Augmented Generation pipeline.

1. User uploads a PDF document.
2. PyMuPDF extracts the document text.
3. The text is divided into smaller overlapping chunks.
4. Sentence Transformers generates embeddings.
5. FAISS stores the embeddings for similarity search.
6. A user submits a question through the Streamlit interface.
7. FAISS retrieves relevant candidate chunks.
8. A Cross-Encoder reranks the retrieved chunks.
9. Relevant context is passed to Google Gemini.
10. Gemini generates an answer using the retrieved context.
11. The application displays the answer with source references.

## Project Structure

```text
Intelligent-Document-Assistant/
│
├── app/
│   ├── advanced_rag_pipeline.py
│   ├── chunker.py
│   ├── embedder.py
│   ├── llm.py
│   ├── pdf_extractor.py
│   ├── rag_pipeline.py
│   ├── reranker.py
│   ├── vector_store.py
│   └── test_*.py
│
├── backend/
│   └── main.py
│
├── frontend.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/saisri1919/intelligent-document-assistant.git
cd intelligent-document-assistant
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

If PowerShell activation is restricted, use the virtual environment's Python executable directly.

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Configure the Gemini API key

Create a `.env` file in the project root.

Copy the structure from `.env.example`:

```env
GEMINI_API_KEY=your_gemini_api_key_here
```

Replace the placeholder with your own API key.

Get a Gemini API key from:

https://aistudio.google.com/api-keys

**Important:** Never upload your `.env` file or expose your API key publicly.

### 6. Start the FastAPI backend

Open the first terminal:

```bash
python -m uvicorn backend.main:app --reload
```

Backend API:

http://127.0.0.1:8000

Interactive API documentation:

http://127.0.0.1:8000/docs

### 7. Start the Streamlit frontend

Open a second terminal:

```bash
python -m streamlit run frontend.py
```

Frontend:

http://localhost:8501

## Usage

1. Start the backend and frontend.
2. Open the Streamlit application.
3. Upload one or more PDF documents.
4. Wait for document processing.
5. Enter a question about the uploaded documents.
6. Review the generated answer and source references.
7. Ask follow-up questions to test conversational context.
8. Start a new chat when you want to reset the conversation.

## Evaluation

The project includes preliminary retrieval and answer-evaluation scripts.

### Retrieval Evaluation

An initial evaluation was conducted using five queries against a 224-page academic syllabus.

| Metric | Result |
|---|---:|
| Test Queries | 5 |
| Queries retrieving an expected page in top 5 | 5 |
| Recall@5 | 100% |
| Mean Reciprocal Rank | 1.000 |

### Answer Evaluation

An initial evaluation using three questions reported:

- 100% expected-keyword completeness across the tested questions.
- Source-page checks passed for all three questions.

**Evaluation limitations:** These are preliminary results from small, manually selected test sets. They do not establish overall factual accuracy, general retrieval performance, or citation reliability. Larger and more diverse benchmarks are needed.

## Current Limitations

- PDF text extraction may not work reliably with scanned documents that lack selectable text.
- Answer quality depends on document quality and retrieval relevance.
- Conversational history is maintained in memory and is not persistent across backend restarts.
- The current implementation uses local storage for document indexes.
- Evaluation coverage is still limited.

## Future Improvements

- OCR support for scanned PDFs.
- Improved retrieval and query expansion.
- More comprehensive RAG evaluation.
- Persistent conversation history.
- Document-level access controls.
- Cloud deployment and scalable storage.
- Improved user interface and document previews.

## Author

**Saisri Kodimela**

B.Tech Computer Science and Engineering  
Artificial Intelligence and Machine Learning

GitHub: https://github.com/saisri1919

---

## Architecture

For the complete system architecture and workflow diagrams, see [ARCHITECTURE.md](ARCHITECTURE.md).

## Screenshots

### Document Upload
![Document Upload](screenshots/document-upload.png)

### Question Answering
![Question Answering](screenshots/question-answering.png)