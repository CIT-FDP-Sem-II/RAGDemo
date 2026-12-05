import chromadb
from config import CHROMA_PATH, COLLECTION_NAME


chroma_client = chromadb.PersistentClient(path = CHROMA_PATH )

collection = chroma_client.get_or_create_collection(name = COLLECTION_NAME)


def add_document(chunks, embeddings, source):
    ids = [f"{source}_{i}" for i in range(len(chunks))]
    metadatas = [{"source": source, "chunk": i} for i in range(len(chunks))]
    collection.add(ids = ids, documents= chunks, embeddings= embeddings, metadatas= metadatas)


def search(query_embedding, top_k = 5):
    results = collection.query(query_embeddings=[query_embedding], n_results=top_k)
    return results
