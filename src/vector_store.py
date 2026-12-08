import os
import hashlib
import numpy as np
import chromadb

from sentence_transformers import SentenceTransformer

from src.config import (
    EMBEDDING_MODEL,
    COLLECTION_NAME,
    VECTOR_STORE_DIRECTORY
)


class EmbeddingManager:

    def __init__(self, model_name=EMBEDDING_MODEL):

        self.model_name = model_name

        print(f"Loading embedding model: {model_name}", flush=True)

        self.model = SentenceTransformer(
            model_name,
            device="cpu"
        )

        print("Embedding model loaded successfully.", flush=True)

    def generate_embeddings(self, texts):

        if not texts:
            return np.empty(
                (0, self.model.get_embedding_dimension())
            )

        embeddings = self.model.encode(
            texts,
            show_progress_bar=False,
            batch_size=8,
            convert_to_numpy=True
        )

        print(f"Generated embeddings: {embeddings.shape}", flush=True)

        return embeddings

class VectorStore:

    def __init__(
        self,
        collection_name=COLLECTION_NAME,
        persist_directory=str(VECTOR_STORE_DIRECTORY)
    ):

        self.collection_name = collection_name

        os.makedirs(persist_directory, exist_ok=True)

        self.client = chromadb.PersistentClient(
            path=persist_directory
        )

        self.collection = self.client.get_or_create_collection(
            name=collection_name,
            metadata={
                "description": "PDF document embeddings for RAG",
                "hnsw:space": "cosine"
            }
        )

        print("Vector store initialized.")
        print(f"Existing documents: {self.collection.count()}")

    def add_documents(self, documents, embeddings):

        if len(documents) != len(embeddings):
            raise ValueError(
                "Documents and embeddings count must match."
            )

        if not documents:
            return

        ids = []
        metadatas = []
        documents_text = []
        embeddings_list = []

        for doc, embedding in zip(documents, embeddings):

            # Generate stable ID to avoid duplicate chunks
            unique_text = (
                doc.metadata.get("source_file", "")
                + str(doc.metadata.get("page", ""))
                + doc.page_content
            )

            doc_id = hashlib.sha256(
                unique_text.encode("utf-8")
            ).hexdigest()

            ids.append(doc_id)

            metadata = {
                key: value
                for key, value in doc.metadata.items()
                if isinstance(value, (str, int, float, bool))
            }

            metadatas.append(metadata)

            documents_text.append(doc.page_content)

            embeddings_list.append(embedding.tolist())

        self.collection.upsert(
            ids=ids,
            embeddings=embeddings_list,
            metadatas=metadatas,
            documents=documents_text
        )

        print(f"Stored {len(documents)} chunks.")

        print(
            f"Total chunks in database: "
            f"{self.collection.count()}"
        )
