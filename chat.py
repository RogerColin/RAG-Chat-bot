import chromadb
import os
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

client = chromadb.PersistentClient(path="database")

collection = client.get_or_create_collection(
    name="pdf_collection"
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