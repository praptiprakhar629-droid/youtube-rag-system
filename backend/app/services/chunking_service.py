def chunk_text(text, chunk_size=300):

    words = text.split()

    chunks = []

    for i in range(0, len(words), chunk_size):

        chunk = " ".join(words[i:i + chunk_size])

        chunks.append(chunk)

    return chunks


# ---------------- TEST ---------------- #

if __name__ == "__main__":

    sample_text = (
        "Python is easy to learn. " * 100
    )

    chunks = chunk_text(sample_text)

    print("Total Chunks:", len(chunks))

    print()

    print(chunks[0][:200])