import json

from embeddings.embedding_service import generate_embedding
from vector_store.faiss_service import (
    load_index,
    search_index
)

from app.services.chunking_service import chunk_text


def retrieve_context(video_id, question, k=3):

    # Load transcript
    with open(
        f"data/transcripts/{video_id}.json",
        "r",
        encoding="utf-8"
    ) as file:

        transcript = json.load(file)

    # Extract full transcript
    full_text = transcript["full_text"]

    # Recreate chunks
    chunks = chunk_text(full_text)

    # Load FAISS index
    index = load_index(
        f"vector_store/indexes/{video_id}.index"
    )

    # Generate question embedding
    query_embedding = generate_embedding(question)

    # Search
    distances, indices = search_index(
        index,
        query_embedding,
        k
    )

    # Collect retrieved chunks
    retrieved_chunks = []

    for i in indices[0]:
        retrieved_chunks.append(chunks[i])

    # Merge into one context
    context = "\n\n".join(retrieved_chunks)

    return context

if __name__ == "__main__":

    context = retrieve_context(
        "dQw4w9WgXcQ",
        "What is this video about?"
    )

    print(context)