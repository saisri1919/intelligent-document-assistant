
def chunk_text(pages, chunk_size=500, overlap=50):
    chunks = []

    for page in pages:
        text = page["text"]
        page_number = page["page"]

        words = text.split()

        start = 0

        while start < len(words):
            end = start + chunk_size

            chunk_words = words[start:end]

            chunk_content = " ".join(chunk_words)

            if chunk_content.strip():
                chunks.append({
                    "text": chunk_content,
                    "page": page_number
                })

            start += chunk_size - overlap

    return chunks
