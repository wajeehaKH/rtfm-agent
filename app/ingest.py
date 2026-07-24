# app/ingest.py

from ingestion.loader import load_documents
from ingestion.chunker import chunk_documents
from ingestion.embeddings import embed_chunks

from redis_client.index import create_index
from redis_client.storage import store_chunks


def ingest():

    documents = load_documents("docs")

    chunks = chunk_documents(documents)

    chunks = embed_chunks(chunks)

    create_index(
        vector_dimension=len(chunks[0]["embedding"])
    )

    store_chunks(chunks)

    print("Ingestion complete")


if __name__ == "__main__":
    ingest()
