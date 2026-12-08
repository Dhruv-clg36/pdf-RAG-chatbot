
from dotenv import load_dotenv
from langchain_groq import ChatGroq

from src.config import GROQ_API_KEY, LLM_MODEL


load_dotenv()


# Initialize Groq LLM
def initialize_llm():

    if not GROQ_API_KEY:
        raise ValueError(
            "GROQ_API_KEY not found. Check your .env file."
        )

    llm = ChatGroq(
        groq_api_key=GROQ_API_KEY,
        model_name=LLM_MODEL,
        temperature=0.1,
        max_tokens=1024
    )

    print("Groq LLM initialized successfully.")

    return llm


# RAG pipeline
def rag_advanced(query, retriever, llm, top_k=3, min_score=0.1, return_context=False):

    # Retrieve relevant documents
    results = retriever.retrieve(query, top_k=top_k, score_threshold=min_score)

    if not results:
        return {
            "answer": "No relevant context found.",
            "sources": [],
            "confidence": 0.0,
            "context": ""
        }

    # Prepare context
    context = "\n\n".join(
        [doc["content"] for doc in results]
    )

    # Prepare sources
    sources = [
        {
            "source": doc["metadata"].get("source_file", "unknown"),
            "page": doc["metadata"].get("page", "unknown"),
            "score": doc["similarity_score"],
            "preview": doc["content"][:300] + "..."
        }
        for doc in results
    ]

    # Confidence score
    confidence = max(doc["similarity_score"] for doc in results)


    prompt = f"""
You are a helpful PDF question-answering assistant.

Use the following context to answer the question.

Instructions:
1. Answer based only on the given context.
2. Do not invent information.
3. If the answer is not available in the context,
   clearly say that the information is not available.
4. Keep the answer clear and concise.

Context:
{context}

Question:
{query}

Answer:
"""

    # Generate answer
    response = llm.invoke(prompt)

    output = {
        "answer": response.content,
        "sources": sources,
        "confidence": confidence
    }

    if return_context:
        output["context"] = context

    return output
