from pypdf import PdfReader
import chromadb

# =========================
# Read PDF
# =========================

reader = PdfReader("Data/FDS 1.pdf")

all_text = ""

for page in reader.pages:
    text = page.extract_text()
    all_text += text

# =========================
# Create Chunks
# =========================

chunk_size = 1000
overlap = 200
step = chunk_size - overlap

chunks = []

for i in range(0, len(all_text), step):
    chunk = all_text[i:i + chunk_size]
    chunks.append(chunk)

print("Total chunks:", len(chunks))

# =========================
# Create ChromaDB Collection
# =========================

client = chromadb.PersistentClient(path = "database")

collection = client.get_or_create_collection("pdf_collection")

# =========================
# Create IDs
# =========================

ids = []

for i in range(len(chunks)):
    ids.append(str(i))

# =========================
# Store Chunks
# =========================

collection.add(
    documents=chunks,
    ids=ids
)

print("Documents are added!")
print("Document count:", collection.count())
