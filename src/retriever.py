from typing import List, Dict, Any
from src.config import TOP_K, MIN_SCORE


class RAGRetriever:
    def __init__(self, vector_store, embedding_manager):
        self.vector_store = vector_store
        self.embedding_manager = embedding_manager

    def retrieve(
        self,
        query: str,
        top_k: int = TOP_K,
        score_threshold: float = MIN_SCORE
    ) -> List[Dict[str, Any]]:

        print(f"\nRetrieving documents for: {query}")

        if self.vector_store.collection.count() == 0:
            return []

        # Generate query embedding
        query_embedding = self.embedding_manager.generate_embeddings([query])[0]
        try:
            # Search in ChromaDB
            results = self.vector_store.collection.query(
                query_embeddings=[query_embedding.tolist()],
                n_results=min(top_k,self.vector_store.collection.count()),
                include=[
                    "documents",
                    "metadatas",
                    "distances"
                ]
            )

            retrieved_docs = []

            if results["documents"] and results["documents"][0]:

                documents = results["documents"][0]
                metadatas = results["metadatas"][0]
                distances = results["distances"][0]
                ids = results["ids"][0]

                for i, (
                    doc_id,
                    document,
                    metadata,
                    distance
                ) in enumerate(zip(
                    ids,
                    documents,
                    metadatas,
                    distances
                )):

                    similarity_score = 1 - distance

                    if similarity_score >= score_threshold:

                        retrieved_docs.append({
                            "id": doc_id,
                            "content": document,
                            "metadata": metadata,
                            "similarity_score": similarity_score,
                            "distance": distance,
                            "rank": i + 1
                        })

            print(
                f"Retrieved {len(retrieved_docs)} relevant chunks."
            )

            return retrieved_docs

        except Exception as e:

            print(f"Retrieval error: {e}")

            return []
