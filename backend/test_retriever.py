from embeddings.embedding_service import generate_embedding
from vector_store.faiss_service import (
    create_index,
    add_embeddings,
    search_index
)

chunks = [
    "Python is a programming language.",
    "Machine Learning is a subset of Artificial Intelligence.",
    "FAISS is a vector database.",
    "RAG retrieves relevant information."
]

# Generate embeddings
embeddings = [generate_embedding(chunk) for chunk in chunks]

# Create FAISS index
dimension = len(embeddings[0])
index = create_index(dimension)

# Add embeddings
add_embeddings(index, embeddings)

# User query
query = "What is AI?"

query_embedding = generate_embedding(query)

# Search
distances, indices = search_index(index, query_embedding, k=2)

print("Top Results:\n")

for i in indices[0]:
    print(chunks[i])