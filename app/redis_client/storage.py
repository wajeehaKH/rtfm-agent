import json

from .client import client
import numpy as np

def store_chunks(chunks):

    for i, chunk in enumerate(chunks):

        key = f"doc:{i}"

        client.hset(
            key,
            mapping={
                "source": chunk["source"],
                "content": chunk["content"],
                "chunk_index": chunk["chunk_index"],
                "embedding": np.array(
                chunk["embedding"],
                dtype=np.float32
            ).tobytes(),

            },
        )

    print(
        f"Stored {len(chunks)} chunks"
    )
