from langchain_community.document_loaders import UnstructuredPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from sentence_transformers import SentenceTransformer
import weaviate

PDF_PATH = "data/nature21056.pdf"


def ingest_text_only():
    print("Loading PDF...")
    loader = UnstructuredPDFLoader(
        PDF_PATH,
        strategy="fast"
    )
    documents = loader.load()

    print(f"Loaded {len(documents)} raw document elements")

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )
    chunks = splitter.split_documents(documents)

    print(f"Split into {len(chunks)} text chunks")

    embedder = SentenceTransformer("all-MiniLM-L6-v2")

    client = weaviate.Client("http://localhost:8080")

    if not client.schema.exists("Document"):
        client.schema.create_class({
            "class": "Document",
            "properties": [
                {"name": "content", "dataType": ["text"]}
            ]
        })

    print("Storing embeddings in Weaviate...")
    for chunk in chunks:
        embedding = embedder.encode(chunk.page_content).tolist()
        client.data_object.create(
            {
                "content": chunk.page_content
            },
            class_name="Document",
            vector=embedding
        )

    print("✅ TEXT INGESTION COMPLETE")


if __name__ == "__main__":
    ingest_text_only()
