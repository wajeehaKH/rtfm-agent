from ollama import Client


client = Client(
    host="http://ollama:11434"
)


def generate_embedding(text: str):
    response = client.embed(
        model="nomic-embed-text",
        input=text,
    )

    return response["embeddings"][0]


def embed_chunks(chunks):
    embedded_chunks = []

    for chunk in chunks:
        vector = generate_embedding(
            chunk["content"]
        )

        embedded_chunks.append(
            {
                **chunk,
                "embedding": vector,
            }
        )

    return embedded_chunks
