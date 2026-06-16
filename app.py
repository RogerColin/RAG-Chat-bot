from pypdf import PdfReader
import chromadb
import os
from dotenv import load_dotenv
import google.generativeai as genai

# =========================
# Load Environment Variables
# =========================

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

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

collection = client.create_collection("pdf_collection")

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

# =========================
# User Question
# =========================

question = input("Ask a question: ")

# =========================
# Retrieve Relevant Chunks
# =========================

result = collection.query(
    query_texts=[question],
    n_results=3
)

# =========================
# Build Context
# =========================

context = "\n".join(result["documents"][0])

# =========================
# Build Prompt
# =========================

prompt = f"""
Answer the question using only the provided context.

Context:
{context}

Question:
{question}
"""

# =========================
# Gemini
# =========================

genai.configure(api_key=api_key)

model = genai.GenerativeModel("gemini-2.5-flash")

response = model.generate_content(prompt)

# =========================
# Output
# =========================

print("\nAnswer:\n")
print(response.text)