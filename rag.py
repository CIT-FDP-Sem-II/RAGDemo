from embeddings import generate_embedding
from vector_store import search
from generator import generate_mcqs


def retrieve(query: str, top_k: int = 5):
    query_embedding = generate_embedding(query)
    results = search(query_embedding, top_k)
    print(results["documents"])
    documents = results["documents"][0]
    metadatas = results["metadatas"][0]
    distances = results["distances"][0]

    retrieved = []
    for doc, md, dis in zip(documents, metadatas, distances):
        retrieved.append({
            "document" : doc,
            "metadata" : md,
            "distance": dis
        })
    print(retrieved)
    return retrieved


def generate_questions(topic: str, count: int = 5, top_k: int = 5):
    results = retrieve(query = topic, top_k=top_k)
    context_parts = []

    for r in results:
        context_parts.append(
            f"""
    Source: {r["metadata"]["source"]}
    Chunk: {r["metadata"]["chunk"]}
    {r["document"]}
"""
        )
    print(context_parts)
    context = "\n\n".join(context_parts)
    questions = generate_mcqs(context, topic, count)

    return {
        "topic": topic,
        "questions":questions
    }
