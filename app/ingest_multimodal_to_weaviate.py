import os
import weaviate
import pdfplumber

PDF_PATH = "data/nature21056.pdf"
IMAGE_DIR = "data/images"

def ingest_multimodal():
    client = weaviate.Client("http://localhost:8080")

    print("Ingesting text and tables...")

    with pdfplumber.open(PDF_PATH) as pdf:
        for page in pdf.pages:
            # Text
            text = page.extract_text()
            if text:
                client.data_object.create(
                    data_object={
                        "content": text,
                        "type": "text",
                        "source": "nature21056.pdf"
                    },
                    class_name="Document"
                )

            # Tables
            tables = page.extract_tables()
            for table in tables:
                table_text = "\n".join(
                    [" | ".join([cell or "" for cell in row]) for row in table]
                )
                client.data_object.create(
                    data_object={
                        "content": table_text,
                        "type": "table",
                        "source": "nature21056.pdf"
                    },
                    class_name="Document"
                )

    print("Ingesting image metadata...")

    for img_file in os.listdir(IMAGE_DIR):
        client.data_object.create(
            data_object={
                "content": f"Image file {img_file}",
                "type": "image",
                "source": os.path.join("data/images", img_file)
            },
            class_name="Document"
        )

    print("✅ Multimodal ingestion complete")

if __name__ == "__main__":
    ingest_multimodal()
