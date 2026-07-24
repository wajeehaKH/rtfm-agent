from app.ingestion.embeddings import generate_embedding
from app.redis_client.search import search_vectors
from app.llm.ollama_client import generate_answer


def ask(question):

    query_vector = generate_embedding(
        question
    )

    results = search_vectors(
        query_vector,
        k=3,
    )

    context = "\n\n".join(
        [
            result["content"]
            for result in results
        ]
    )

    answer = generate_answer(
        question,
        context,
    )

    return answer
