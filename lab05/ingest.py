
import os
import chromadb


# Split the text into smaller chunks
def split(text: str, size: int = 500, overlap: int = 100) -> list[str]:
    chunks = []
    start = 0

    while start < len(text):
        end = start + size
        chunk = text[start:end].strip()

        if chunk:
            chunks.append(chunk)

        start += size - overlap

    return chunks


# Get the documents from the docs folder
docs_folder = "docs"

files = sorted(
    file for file in os.listdir(docs_folder)
    if file.endswith((".md", ".txt"))
)

all_chunks = []

# Read each file and split its content
for filename in files:
    file_path = os.path.join(docs_folder, filename)

    with open(file_path, "r", encoding="utf-8") as file:
        text = file.read()

    chunks = split(text)

    for chunk in chunks:
        all_chunks.append({
            "source": filename,
            "text": chunk
        })

    print(f"{filename}: {len(chunks)} chunks created")


print(f"\nTotal chunks: {len(all_chunks)}")


# Save the chunks in Chroma
client = chromadb.PersistentClient(path="db")
collection = client.get_or_create_collection("clinic")

collection.upsert(
    ids=[f"{chunk['source']}-{i}" for i, chunk in enumerate(all_chunks)],
    documents=[chunk["text"] for chunk in all_chunks],
    metadatas=[{"source": chunk["source"]} for chunk in all_chunks]
)

print(f"{collection.count()} chunks stored in Chroma")
