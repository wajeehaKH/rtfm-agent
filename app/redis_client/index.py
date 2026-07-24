from redis.commands.search.field import (
    TextField,
    VectorField,
)
from redis.commands.search.index_definition import (
    IndexDefinition,
    IndexType,
)
from redis.exceptions import ResponseError

from .client import client


INDEX_NAME = "docs-index"

def index_exists():

    try:
        client.ft(INDEX_NAME).info()
        return True

    except ResponseError:
        return False



def create_index(vector_dimension):

    try:
        client.ft(INDEX_NAME).info()
        print("Index already exists")
        return

    except Exception:
        pass


    schema = (
        TextField("source"),
        TextField("content"),

        VectorField(
            "embedding",
            "FLAT",
            {
                "TYPE": "FLOAT32",
                "DIM": vector_dimension,
                "DISTANCE_METRIC": "COSINE",
            },
        ),
    )


    definition = IndexDefinition(
        prefix=["doc:"],
        index_type=IndexType.HASH,
    )


    client.ft(INDEX_NAME).create_index(
        fields=schema,
        definition=definition,
    )

    print("Index created")
