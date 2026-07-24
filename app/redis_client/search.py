import json

from redis.commands.search.query import Query

from app.redis_client.client import client
import numpy as np

INDEX_NAME = "docs-index"


def search_vectors(query_vector, k=3):

    vector_bytes = np.array(
        query_vector,
        dtype=np.float32,
    ).tobytes()



    query = (
        Query(
            f"*=>[KNN {k} @embedding $vector "
            "AS score]"
        )
        .sort_by("score")
        .return_fields(
            "source",
            "content",
            "score",
        )
        .dialect(2)
    )

    results = client.ft(INDEX_NAME).search(
        query,
        query_params={
            "vector": vector_bytes
        },
    )

    documents = []

    for doc in results.docs:
        documents.append(
            {
                "source": doc.source,
                "content": doc.content,
                "score": doc.score,
            }
        )

    return documents
