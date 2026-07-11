import json
import os

from app.services.chunking_service import chunk_text
from embeddings.embedding_service import generate_embedding
from vector_store.faiss_service import (
    create_index,
    add_embeddings,
    save_index
)


def build_video_index(video_id):

    transcript_path = f"data/transcripts/{video_id}.json"

    if not os.path.exists(transcript_path):
        raise FileNotFoundError("Transcript not found.")

    with open(transcript_path, "r", encoding="utf-8") as file:
        transcript = json.load(file)

    full_text = transcript["full_text"]

    chunks = chunk_text(full_text)

    embeddings = []

    for chunk in chunks:
        embeddings.append(generate_embedding(chunk))

    dimension = len(embeddings[0])

    index = create_index(dimension)

    add_embeddings(index, embeddings)

    os.makedirs("vector_store/indexes", exist_ok=True)

    save_index(
        index,
        f"vector_store/indexes/{video_id}.index"
    )

    return len(chunks)

if __name__ == "__main__":

    total_chunks = build_video_index("dQw4w9WgXcQ")

    print("Total Chunks:", total_chunks)