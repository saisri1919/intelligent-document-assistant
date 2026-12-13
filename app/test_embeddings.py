
from pdf_extractor import extract_text
from chunker import chunk_text
from embedder import generate_embeddings

# Extract PDF text
pages = extract_text("sample.pdf")

# Create chunks
chunks = chunk_text(pages)

# Generate embeddings
embeddings = generate_embeddings(chunks)

# Display results
print("Embedding generation successful!")

print("Total chunks:", len(chunks))
print("Embedding shape:", embeddings.shape)

print("\nFirst embedding:")
print(embeddings[0])
