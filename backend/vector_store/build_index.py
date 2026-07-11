import json
import os

from app.services.chunking_service import chunk_text
from embeddings.embedding_service import generate_embedding
from vector_store.faiss_service import (
    create_index,
    add_embeddings,
    save_index
)


def build_faiss_index(video_id):

    transcript_path = f"data/transcripts/{video_id}.json"

    if not os.path.exists(transcript_path):
        print("Transcript not found.")
        return

    with open(transcript_path, "r", encoding="utf-8") as file:
        transcript = json.load(file)

    chunks = chunk_text(transcript)

    embeddings = [
        generate_embedding(chunk)
        for chunk in chunks
    ]

    dimension = len(embeddings[0])

    index = create_index(dimension)

    add_embeddings(index, embeddings)

    os.makedirs("vector_store/indexes", exist_ok=True)

    save_index(
        index,
        f"vector_store/indexes/{video_id}.index"
    )

    print("FAISS index created successfully!")
    print("Total Chunks:", len(chunks))


if __name__ == "__main__":

    build_faiss_index("dQw4w9WgXcQ")