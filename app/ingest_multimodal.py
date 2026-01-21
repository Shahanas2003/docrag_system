import pdfplumber
import weaviate
from weaviate.classes.config import Configure, Property, DataType

PDF_PATH = "data/nature21056.pdf"


def ingest_pdf():
    print("📄 Loading PDF (text + tables)...")

    # ✅ FIXED: Docker-safe Weaviate connection
    client = weaviate.connect_to_custom(
        http_host="weaviate",
        http_port=8080,
        http_secure=False,
        grpc_host="weaviate",
        grpc_port=50051,
        grpc_secure=False,
    )

    if not client.collections.exists("Document"):
        print("🧱 Creating Weaviate collection: Document")

        client.collections.create(
            name="Document",
            properties=[
                Property(name="content", data_type=DataType.TEXT),
                Property(name="source", data_type=DataType.TEXT),
                Property(name="chunk_type", data_type=DataType.TEXT),
            ],
            vectorizer_config=Configure.Vectorizer.none(),
        )
    else:
        print("✅ Collection 'Document' already exists")

    collection = client.collections.get("Document")

    with pdfplumber.open(PDF_PATH) as pdf:
        for page_number, page in enumerate(pdf.pages, start=1):
            text = page.extract_text()
            if text:
                collection.data.insert(
                    {
                        "content": text,
                        "source": f"{PDF_PATH}#page={page_number}",
                        "chunk_type": "text",
                    }
                )

            tables = page.extract_tables()
            for table in tables:
                table_text = "\n".join(
                    [" | ".join([str(cell) if cell else "" for cell in row]) for row in table]
                )

                if table_text.strip():
                    collection.data.insert(
                        {
                            "content": table_text,
                            "source": f"{PDF_PATH}#page={page_number}",
                            "chunk_type": "table",
                        }
                    )

    client.close()
    print("✅ Ingestion completed successfully")


if __name__ == "__main__":
    ingest_pdf()
