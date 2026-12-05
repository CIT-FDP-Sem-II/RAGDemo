from document_loader import load_text
from chunker import split_text
from embeddings import generate_embedding
from vector_store import add_document
from rag import generate_questions


def ingest_document(file_path):
    print("Reading document....")
    text = load_text(file_path)

    print("CHARACTER COUNT:", len(text))

    print("Start splitting text")
    chunks = split_text(text)
    print("Chunks count: ", len(chunks))
    embeddings = []

    for i, chunk in enumerate(chunks):
        embedding = generate_embedding(chunk)
        embeddings.append(embedding)

    add_document(chunks, embeddings, file_path)

def main():
    while True:
        print("======= RAG MCQ GENERATOR=======")
        print("1. Upload document")
        print("2. Generate MCQS")
        print("3. Exit")

        choice = input("\n Enter choice")

        if choice == "1":
            file_path = input("Enter file path")
            print(file_path)
            ingest_document(file_path)
        elif choice == "2":
            topic = input("Enter the topic")
            count = int(input("Enter no of questions:"))
            result = generate_questions(topic, count)
            print("=============================")
            print(result["questions"])
            print("=============================")
        elif choice == "3":
            break
        else:
            print("Invalid choice")




if __name__ == "__main__":
    main()
    
