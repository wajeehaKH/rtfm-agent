def chunk_document(document, chunk_size=500, overlap=50):
    text = document["content"]

    chunks = []

    start = 0
    length = len(text)

    while start < length:
        end = start + chunk_size

        chunk_text = text[start:end]

        chunks.append(
            {
                "source": document["source"],
                "content": chunk_text,
                "chunk_index": len(chunks),
            }
        )

        start = end - overlap

    return chunks


def chunk_documents(documents, chunk_size=500, overlap=50):
    all_chunks = []

    for document in documents:
        chunks = chunk_document(
            document,
            chunk_size,
            overlap,
        )

        all_chunks.extend(chunks)

    return all_chunks
