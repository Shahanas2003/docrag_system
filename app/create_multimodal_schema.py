import weaviate

def create_schema():
    client = weaviate.Client("http://localhost:8080")

    # Delete existing schema if present
    if client.schema.exists("Document"):
        client.schema.delete_class("Document")

    schema = {
        "class": "Document",
        "description": "Multimodal document chunks",
        "properties": [
            {
                "name": "content",
                "dataType": ["text"],
                "description": "Text or table content"
            },
            {
                "name": "type",
                "dataType": ["text"],
                "description": "text | table | image"
            },
            {
                "name": "source",
                "dataType": ["text"],
                "description": "Source file or image path"
            }
        ]
    }

    client.schema.create_class(schema)
    print("✅ Multimodal schema created")

if __name__ == "__main__":
    create_schema()
