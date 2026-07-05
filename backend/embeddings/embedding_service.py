from sentence_transformers import SentenceTransformer
model = SentenceTransformer("all-MiniLM-L6-v2")
def generate_embedding(text):
    embedding = model.encode(text)
    return embedding

if __name__ == "__main__":

    sentences = [
        "Python is a programming language.",
        "Artificial Intelligence uses machine learning.",
        "FAISS is a vector database.",
        "RAG retrieves relevant information."
    ]

    embeddings = model.encode(sentences)

    print("Total Embeddings:", len(embeddings))
    print("Dimension:", len(embeddings[0]))