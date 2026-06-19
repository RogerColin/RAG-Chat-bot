from pypdf import PdfReader
import chromadb
import uuid


# =========================
# Ingestion Function
# =========================

def ingest_pdf(pdf_path):

    # Read PDF

    reader = PdfReader(pdf_path)

    all_text = ""

    for page in reader.pages:
        text = page.extract_text()

        if text:
            all_text += text

    # Create Chunks

    chunk_size = 1000
    overlap = 200
    step = chunk_size - overlap

    chunks = []

    for i in range(0, len(all_text), step):
        chunk = all_text[i:i + chunk_size]
        chunks.append(chunk)

    print("Total chunks:", len(chunks))

    # Connect to ChromaDB

    client = chromadb.PersistentClient(
        path="database"
    )

    # Delete old collection
    # This makes the chatbot work with only one PDF at a time

    try:
        client.delete_collection("pdf_collection")
    except:
        pass

    # Create fresh collection

    collection = client.get_or_create_collection(
        "pdf_collection"
    )

    # Create Unique IDs

    ids = []

    for _ in chunks:
        ids.append(str(uuid.uuid4()))

    # Store Chunks

    print("Document count before:", collection.count())

    print("Sample IDs:", ids[:5])

    collection.add(
        documents=chunks,
        ids=ids
    )

    print("Document count after:", collection.count())

    print("Documents are added!")
    print("Document count:", collection.count())


# =========================
# Main Program
# =========================

if __name__ == "__main__":

    ingest_pdf("Data/FDS 1.pdf")