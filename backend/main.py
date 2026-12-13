
import sys
import json
import uuid
import tempfile
import shutil
from pathlib import Path

import faiss

from fastapi import FastAPI, UploadFile, File, HTTPException
from pydantic import BaseModel

# Project paths
PROJECT_ROOT = Path(__file__).resolve().parent.parent
APP_FOLDER = PROJECT_ROOT / "app"
STORAGE_FOLDER = PROJECT_ROOT / "storage"

sys.path.insert(0, str(APP_FOLDER))

from advanced_rag_pipeline import (
    initialize_advanced_knowledge_base,
    retrieve_advanced_context
)

from llm import (
    generate_answer,
    contextualize_question
)


STORAGE_FOLDER.mkdir(parents=True, exist_ok=True)

app = FastAPI(
    title="Intelligent Document Assistant",
    description="Conversational Multi-Document RAG System",
    version="4.0.0"
)

documents = {}
conversations = {}


class QuestionRequest(BaseModel):
    question: str
    conversation_id: str | None = None


def save_document(doc_id, document):

    folder = STORAGE_FOLDER / doc_id
    folder.mkdir(parents=True, exist_ok=True)

    faiss.write_index(
        document["index"],
        str(folder / "index.faiss")
    )

    with open(
        folder / "chunks.json",
        "w",
        encoding="utf-8"
    ) as file:
        json.dump(
            document["chunks"],
            file,
            ensure_ascii=False
        )

    with open(
        folder / "metadata.json",
        "w",
        encoding="utf-8"
    ) as file:
        json.dump(
            {"filename": document["filename"]},
            file,
            ensure_ascii=False
        )


def load_documents():

    documents.clear()

    for folder in STORAGE_FOLDER.iterdir():

        if not folder.is_dir():
            continue

        try:
            index_path = folder / "index.faiss"
            chunks_path = folder / "chunks.json"
            metadata_path = folder / "metadata.json"

            if not all(
                path.exists()
                for path in [
                    index_path,
                    chunks_path,
                    metadata_path
                ]
            ):
                continue

            index = faiss.read_index(str(index_path))

            with open(chunks_path, "r", encoding="utf-8") as file:
                chunks = json.load(file)

            with open(metadata_path, "r", encoding="utf-8") as file:
                metadata = json.load(file)

            if index.ntotal != len(chunks):
                print(f"Skipping inconsistent document: {folder.name}")
                continue

            documents[folder.name] = {
                "filename": metadata["filename"],
                "index": index,
                "chunks": chunks
            }

            print(f"Restored document: {metadata['filename']}")

        except Exception as error:
            print(f"Could not restore {folder.name}: {error}")


load_documents()


@app.get("/health")
def health_check():

    return {
        "status": "running",
        "total_documents": len(documents),
        "active_conversations": len(conversations)
    }


@app.get("/documents")
def list_documents():

    return {
        "documents": [
            {
                "id": doc_id,
                "filename": doc["filename"],
                "total_chunks": len(doc["chunks"])
            }
            for doc_id, doc in documents.items()
        ]
    }


@app.post("/upload")
def upload_pdf(file: UploadFile = File(...)):

    if not file.filename or not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Please upload a valid PDF."
        )

    doc_id = str(uuid.uuid4())

    try:

        with tempfile.TemporaryDirectory() as temp_dir:

            pdf_path = Path(temp_dir) / "uploaded_document.pdf"

            with open(pdf_path, "wb") as destination:
                destination.write(file.file.read())

            if pdf_path.stat().st_size == 0:
                raise HTTPException(
                    status_code=400,
                    detail="Uploaded PDF is empty."
                )

            index, chunks = initialize_advanced_knowledge_base(
                str(pdf_path)
            )

        document = {
            "filename": file.filename,
            "index": index,
            "chunks": chunks
        }

        save_document(doc_id, document)
        documents[doc_id] = document

        return {
            "message": "PDF uploaded and saved successfully!",
            "document_id": doc_id,
            "filename": file.filename,
            "total_chunks": len(chunks),
            "total_documents": len(documents)
        }

    except HTTPException:
        raise

    except Exception as error:

        folder = STORAGE_FOLDER / doc_id

        if folder.exists():
            shutil.rmtree(folder, ignore_errors=True)

        raise HTTPException(
            status_code=500,
            detail=f"PDF processing failed: {str(error)}"
        )


@app.post("/ask")
def ask_question(request: QuestionRequest):

    if not documents:
        raise HTTPException(
            status_code=400,
            detail="Please upload at least one PDF."
        )

    question = request.question.strip()

    if not question:
        raise HTTPException(
            status_code=400,
            detail="Question cannot be empty."
        )

    try:

        # Create or retrieve a conversation
        conversation_id = request.conversation_id

        if conversation_id is None:
            conversation_id = str(uuid.uuid4())
            conversations[conversation_id] = []

        elif conversation_id not in conversations:
            raise HTTPException(
                status_code=404,
                detail="Conversation not found. Start a new chat."
            )

        history = conversations[conversation_id]

        # Convert follow-up into a standalone question
        standalone_question = contextualize_question(
            question,
            history
        )

        # Retrieve from every uploaded document
        all_results = []

        for doc_id, doc in documents.items():

            results = retrieve_advanced_context(
                standalone_question,
                doc["index"],
                doc["chunks"],
                candidate_count=15,
                final_count=5
            )

            for result in results:

                all_results.append({
                    "document_id": doc_id,
                    "filename": doc["filename"],
                    "text": result["text"],
                    "page": result["page"],
                    "rerank_score": result["rerank_score"]
                })

        all_results.sort(
            key=lambda item: item["rerank_score"],
            reverse=True
        )

        selected_results = all_results[:5]

        if not selected_results:
            raise HTTPException(
                status_code=404,
                detail="No relevant information found."
            )

        # Prepare document context
        context = ""

        for result in selected_results:

            context += (
                f"\n[Document: {result['filename']} | "
                f"Page: {result['page']}]\n"
                f"{result['text']}\n"
            )

        # Generate contextual answer
        answer = generate_answer(
            standalone_question,
            context,
            history
        )

        sources = [
            {
                "document_id": result["document_id"],
                "filename": result["filename"],
                "page": result["page"],
                "rerank_score": round(
                    result["rerank_score"], 4
                )
            }
            for result in selected_results
        ]

        # Store conversation turn only after successful generation
        history.extend([
            {
                "role": "user",
                "content": question
            },
            {
                "role": "assistant",
                "content": answer
            }
        ])

        # Retain only the latest 6 messages
        conversations[conversation_id] = history[-6:]

        return {
            "conversation_id": conversation_id,
            "question": question,
            "standalone_question": standalone_question,
            "answer": answer,
            "sources": sources
        }

    except HTTPException:
        raise

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Question answering failed: {str(error)}"
        )


@app.delete("/documents/{document_id}")
def delete_document(document_id: str):

    if document_id not in documents:
        raise HTTPException(
            status_code=404,
            detail="Document not found."
        )

    filename = documents[document_id]["filename"]

    del documents[document_id]

    folder = STORAGE_FOLDER / document_id

    if folder.exists():
        shutil.rmtree(folder)

    return {
        "message": "Document deleted successfully.",
        "filename": filename,
        "total_documents": len(documents)
    }


@app.delete("/conversations/{conversation_id}")
def delete_conversation(conversation_id: str):

    if conversation_id not in conversations:
        raise HTTPException(
            status_code=404,
            detail="Conversation not found."
        )

    del conversations[conversation_id]

    return {
        "message": "Conversation deleted successfully."
    }
