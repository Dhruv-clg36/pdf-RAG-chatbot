<<<<<<< HEAD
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


def main():

    print("\n========== PDF RAG APPLICATION ==========\n")

    # 1. Load PDF documents
    documents = process_all_pdf(PDF_DIRECTORY)

    if not documents:
        print("No PDF documents found in data folder.")
        return

    # 2. Split documents into chunks
    chunks = split_documents(documents)

    # 3. Initialize embedding manager
    embedding_manager = EmbeddingManager()

    # 4. Generate embeddings
    texts = [doc.page_content for doc in chunks]

    embeddings = embedding_manager.generate_embeddings(texts)

    # 5. Initialize vector store
    vector_store = VectorStore()

    # 6. Store document embeddings
    vector_store.add_documents(chunks, embeddings)

    # 7. Initialize retriever
    retriever = RAGRetriever(
        vector_store,
        embedding_manager
    )

    # 8. Initialize Groq LLM
    llm = initialize_llm()

    print("\nRAG application is ready!")

    # 9. Ask questions
    while True:

        query = input("\nAsk a question (type exit to stop): ")

        if query.lower().strip() == "exit":
            print("Exiting RAG application.")
            break

        if not query.strip():
            print("Please enter a question.")
            continue

        result = rag_advanced(
            query,
            retriever,
            llm,
            top_k=TOP_K,
            min_score=MIN_SCORE,
            return_context=True
        )

        print("\n========== ANSWER ==========")

        print(result["answer"])

        print("\n========== SOURCES ==========")

        for source in result["sources"]:
            print(source)

        print("\nConfidence:", result["confidence"])

        print("\nContext Preview:")
        print(result.get("context", "")[:300])


if __name__ == "__main__":
    main()
=======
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


def main():

    print("\n========== PDF RAG APPLICATION ==========\n")

    # 1. Load PDF documents
    documents = process_all_pdf(PDF_DIRECTORY)

    if not documents:
        print("No PDF documents found in data folder.")
        return

    # 2. Split documents into chunks
    chunks = split_documents(documents)

    # 3. Initialize embedding manager
    embedding_manager = EmbeddingManager()

    # 4. Generate embeddings
    texts = [doc.page_content for doc in chunks]

    embeddings = embedding_manager.generate_embeddings(texts)

    # 5. Initialize vector store
    vector_store = VectorStore()

    # 6. Store document embeddings
    vector_store.add_documents(chunks, embeddings)

    # 7. Initialize retriever
    retriever = RAGRetriever(
        vector_store,
        embedding_manager
    )

    # 8. Initialize Groq LLM
    llm = initialize_llm()

    print("\nRAG application is ready!")

    # 9. Ask questions
    while True:

        query = input("\nAsk a question (type exit to stop): ")

        if query.lower().strip() == "exit":
            print("Exiting RAG application.")
            break

        if not query.strip():
            print("Please enter a question.")
            continue

        result = rag_advanced(
            query,
            retriever,
            llm,
            top_k=TOP_K,
            min_score=MIN_SCORE,
            return_context=True
        )

        print("\n========== ANSWER ==========")

        print(result["answer"])

        print("\n========== SOURCES ==========")

        for source in result["sources"]:
            print(source)

        print("\nConfidence:", result["confidence"])

        print("\nContext Preview:")
        print(result.get("context", "")[:300])


if __name__ == "__main__":
    main()
>>>>>>> 26fa6cee85f7843d8891eaf94be529b42ed77408
