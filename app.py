from pypdf import PdfReader
import chromadb

reader = PdfReader("Data/FDS 1.pdf")

all_text = ""

for page in reader.pages:
    text = page.extract_text()
    all_text+=text

chunk_size = 1000
overlap = 200
step = chunk_size - overlap

chunks = []

for i in range(0,len(all_text),step):
    chunk = all_text[i:i+chunk_size]
    chunks.append(chunk)

print("Total chunks:",len(chunks))


import chromadb

client = chromadb.Client()

collection = client.create_collection("pdf_collection")


ids = []

for i in range(len(chunks)):
    ids.append(str(i))

collection.add(
    documents = chunks,
    ids = ids
)

question = input("Ask a question: ")

result = collection.query(
    query_texts = [question],
    n_results = 3
)

context = "\n".join(result["documents"][0])

prompt = f"""
Answer the question using only the provided context.

Context:
{context}

Question:
{question}
"""

import google.generativeai as genai

genai.configure(api_key="Your-Key")

model = genai.GenerativeModel("gemini-2.5-flash")

response = model.generate_content(prompt)

print("\nAnswer:\n")
print(response.text)