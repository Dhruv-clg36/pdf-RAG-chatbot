import shutil
from contextlib import asynccontextmanager

from fastapi import FastAPI, UploadFile, File, HTTPException
from pydantic import BaseModel
from pathlib import Path

from src.config import (
    PDF_DIRECTORY,
    TOP_K,
    MIN_SCORE
)

from src.document_processor import (
    process_all_pdf,
    split_documents
)

from src.vector_store import (
    EmbeddingManager,
    VectorStore
)

from src.retriever import RAGRetriever

from src.rag_pipeline import (
    initialize_llm,
    rag_advanced
)


@asynccontextmanager
async def lifespan(app: FastAPI):

    print("STEP 1: Initializing RAG application...", flush=True)

    print("STEP 2: Loading embedding model...", flush=True)
    embedding_manager = EmbeddingManager()
    print("STEP 2 DONE", flush=True)

    print("STEP 3: Initializing vector store...", flush=True)
    vector_store = VectorStore()
    print("STEP 3 DONE", flush=True)

    print("STEP 4: Initializing retriever...", flush=True)
    retriever = RAGRetriever(
        vector_store,
        embedding_manager
    )
    print("STEP 4 DONE", flush=True)

    print("STEP 5: Initializing Groq LLM...", flush=True)
    llm = initialize_llm()
    print("STEP 5 DONE", flush=True)

    app.state.embedding_manager = embedding_manager
    app.state.vector_store = vector_store
    app.state.retriever = retriever
    app.state.llm = llm

    print("RAG application is ready!", flush=True)

    yield

    print("Shutting down RAG application...", flush=True)


app = FastAPI(
    title="PDF RAG API",
    description="PDF Question Answering using RAG",
    version="1.0.0",
    lifespan=lifespan
)


# Request model
class QueryRequest(BaseModel):

    query: str

    top_k: int = TOP_K

    min_score: float = MIN_SCORE


# Home endpoint
@app.get("/")
def home():

    return {
        "message": "Welcome to PDF RAG API",
        "docs": "/docs"
    }


# Health endpoint
@app.get("/api/health")
def health_check():

    return {
        "status": "running",
        "message": "RAG API is working"
    }


# PDF upload and ingestion endpoint
@app.post("/api/upload")
def upload_pdf(file: UploadFile = File(...)):

    if not file.filename or not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are allowed."
        )

    try:

        # Save PDF
        file_path = Path(PDF_DIRECTORY) / Path(file.filename).name

        with file_path.open("wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        # Load all PDFs
        documents = process_all_pdf(PDF_DIRECTORY)

        if not documents:
            raise HTTPException(
                status_code=400,
                detail="No readable PDF documents found."
            )

        # Split documents
        chunks = split_documents(documents)

        # Generate embeddings
        texts = [doc.page_content for doc in chunks]

        embeddings = app.state.embedding_manager.generate_embeddings(
            texts
        )

        # Store in ChromaDB
        app.state.vector_store.add_documents(
            chunks,
            embeddings
        )

        return {
            "message": "PDF uploaded and processed successfully!",
            "filename": file.filename,
            "pages": len(documents),
            "chunks": len(chunks),
            "total_vectors": app.state.vector_store.collection.count()
        }

    except HTTPException:
        raise

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )

    finally:
        file.file.close()


# Question answering endpoint
@app.post("/api/query")
def query_pdf(request: QueryRequest):

    if not request.query.strip():
        raise HTTPException(
            status_code=400,
            detail="Question cannot be empty."
        )

    if not 1 <= request.top_k <= 20:
        raise HTTPException(
            status_code=400,
            detail="top_k must be between 1 and 20."
        )

    if not 0 <= request.min_score <= 1:
        raise HTTPException(
            status_code=400,
            detail="min_score must be between 0 and 1."
        )

    try:

        result = rag_advanced(
            query=request.query,
            retriever=app.state.retriever,
            llm=app.state.llm,
            top_k=request.top_k,
            min_score=request.min_score,
            return_context=False
        )

        return result

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )