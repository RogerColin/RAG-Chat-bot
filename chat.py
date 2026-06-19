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
# Chat Function
# =========================

def ask_question(question):

    # Connect to ChromaDB
    client = chromadb.PersistentClient(
        path="database"
    )

    collection = client.get_or_create_collection(
        name="pdf_collection"
    )

    # Retrieve most relevant chunks
    result = collection.query(
        query_texts=[question],
        n_results=3
    )

    print("\nRetrieved Chunks:\n")
    print(result["documents"][0])

    # Combine retrieved chunks into one string
    context = "\n".join(
        result["documents"][0]
    )

    # Build prompt for Gemini
    prompt = f"""
Answer the question using only the provided context.

Context:
{context}

Question:
{question}
"""

    # Configure Gemini
    genai.configure(
        api_key=api_key
    )

    model = genai.GenerativeModel(
        "gemini-2.5-flash"
    )

    # Generate answer
    response = model.generate_content(
        prompt
    )

    # Return only the answer text
    return response.text


# =========================
# Main Program
# =========================

if __name__ == "__main__":

    question = input(
        "Ask a question: "
    )

    answer = ask_question(
        question
    )

    print("\nAnswer:\n")
    print(answer)