import requests
import weaviate
from weaviate.connect import ConnectionParams
from weaviate.classes.query import MetadataQuery


OLLAMA_EMBED_URL = "http://host.docker.internal:11434/api/embeddings"
OLLAMA_MODEL = "tinyllama"


def embed_text(text: str) -> list[float]:
    """Get embedding from Ollama"""
    response = requests.post(
        OLLAMA_EMBED_URL,
        json={
            "model": OLLAMA_MODEL,
            "prompt": text,
        },
        timeout=60,
    )
    response.raise_for_status()
    return response.json()["embedding"]


def retrieve(query: str, limit: int = 5):
    # 1️⃣ Embed the query
    vector = embed_text(query)

    # 2️⃣ Connect to Weaviate (Docker network)
    client = weaviate.WeaviateClient(
        connection_params=ConnectionParams.from_params(
            http_host="weaviate",
            http_port=8080,
            http_secure=False,
            grpc_host="weaviate",
            grpc_port=50051,
            grpc_secure=False,
        )
    )

    client.connect()

    try:
        collection = client.collections.get("Document")

        # 3️⃣ VECTOR SEARCH (NOT near_text)
        response = collection.query.near_vector(
            near_vector=vector,
            limit=limit,
            return_metadata=MetadataQuery(distance=True),
        )

        docs = []
        for obj in response.objects:
            docs.append(obj.properties.get("content", ""))

        return docs

    finally:
        client.close()
