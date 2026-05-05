import chromadb

client = chromadb.Client()
collection = client.get_or_create_collection(name="documents")

def store_embeddings(chunks, embeddings, filename):
    for i, chunk in enumerate(chunks):
        collection.add(
            documents=[chunk],
            embeddings=[embeddings[i].tolist()],
            ids=[f"{filename}_{i}"]
        )