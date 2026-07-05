import faiss
import numpy as np


def create_index(dimension):
    index = faiss.IndexFlatL2(dimension)
    return index


def add_embeddings(index, embeddings):
    embeddings = np.array(embeddings, dtype=np.float32)
    index.add(embeddings)


def save_index(index, path):
    faiss.write_index(index, path)


def load_index(path):
    return faiss.read_index(path)


def search_index(index, query_embedding, k=3):
    query_embedding = np.array([query_embedding], dtype=np.float32)

    distances, indices = index.search(query_embedding, k)

    return distances, indices


# ---------------- TESTING ---------------- #

if __name__ == "__main__":

    embeddings = np.random.rand(5, 384).astype(np.float32)

    index = create_index(384)

    add_embeddings(index, embeddings)

    query = np.random.rand(384).astype(np.float32)

    distances, indices = search_index(index, query)

    print("Nearest indices:", indices)
    print("Distances:", distances)