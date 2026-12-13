
from pdf_extractor import extract_text
from chunker import chunk_text

# Load the PDF
pdf_path = "sample.pdf"

pages = extract_text(pdf_path)

# Divide extracted text into chunks
chunks = chunk_text(pages)

# Display results
print("PDF extraction completed!")
print("Total pages:", len(pages))
print("Total chunks created:", len(chunks))

print("\n--- FIRST 3 CHUNKS ---")

for index, chunk in enumerate(chunks[:3], start=1):
    print(f"\nCHUNK {index}")
    print("Page:", chunk["page"])
    print("Text:", chunk["text"][:300])
    print("-" * 50)
