
import fitz
import os


def extract_text(pdf_path):

    if not os.path.exists(pdf_path):
        print("Error: PDF file not found.")
        return

    document = fitz.open(pdf_path)

    print(f"\nPDF opened successfully!")
    print(f"Total pages: {len(document)}")

    extracted_pages = []

    for page_number, page in enumerate(document, start=1):

        text = page.get_text()

        extracted_pages.append({
            "page": page_number,
            "text": text
        })

    document.close()

    print("\nText extraction completed!")

    return extracted_pages


if __name__ == "__main__":

    pdf_path = "sample.pdf"

    pages = extract_text(pdf_path)

    if pages:
        for page in pages:
            print(f"\n--- PAGE {page['page']} ---")
            print(page["text"][:1000])
