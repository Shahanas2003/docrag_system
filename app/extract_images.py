import fitz  # PyMuPDF
import os

PDF_PATH = "data/nature21056.pdf"
OUTPUT_DIR = "data/images"

def extract_images():
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    doc = fitz.open(PDF_PATH)
    img_count = 0

    for page_index in range(len(doc)):
        page = doc[page_index]
        images = page.get_images(full=True)

        for img in images:
            xref = img[0]
            base_image = doc.extract_image(xref)
            image_bytes = base_image["image"]
            image_ext = base_image["ext"]

            img_filename = f"page{page_index+1}_img{img_count}.{image_ext}"
            img_path = os.path.join(OUTPUT_DIR, img_filename)

            with open(img_path, "wb") as f:
                f.write(image_bytes)

            img_count += 1

    print(f"Extracted {img_count} images")

if __name__ == "__main__":
    extract_images()
