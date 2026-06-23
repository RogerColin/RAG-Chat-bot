import chromadb
import os

from dotenv import load_dotenv
from groq import Groq

# =========================
# Load Environment Variables
# =========================

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError(
        "GROQ_API_KEY not found in .env"
    )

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

    # Check if PDF exists
    if collection.count() == 0:
        return (
            "Please upload and process a PDF first."
        )

    # Retrieve most relevant chunks
    result = collection.query(
        query_texts=[question],
        n_results=3
    )

    # Check retrieval results
    if not result["documents"][0]:
        return (
            "I could not find relevant information "
            "in the uploaded document."
        )

    print("\nRetrieved Chunks:\n")
    print(result["documents"][0])

    # Combine retrieved chunks
    context = "\n".join(
        result["documents"][0]
    )

    # Build Prompt
    prompt = f"""
You are a helpful AI assistant that answers questions about an uploaded document.

Instructions:
- Answer naturally and directly.
- Use the document information provided below.
- Do not mention context, retrieved chunks, source text, or document excerpts.
- Do not explain your reasoning.
- Do not use <think> tags.
- Keep answers concise and informative.
- If the answer cannot be determined from the document, respond exactly with:

"I could not find that information in the uploaded document."

Document Information:
{context}

Question:
{question}

Answer:
"""

    # Create Groq Client
    groq_client = Groq(
        api_key=api_key
    )

    # Generate Response
    response = groq_client.chat.completions.create(
        model="qwen/qwen3-32b",
        messages=[
            {
                "role": "system",
                "content": (
                    "You are a helpful document assistant. "
                    "Answer naturally and directly. "
                    "Never reveal chain of thought. "
                    "Never output <think> tags. "
                    "Only provide the final answer."
                )
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.2
    )

    # Extract Answer
    answer = (
        response
        .choices[0]
        .message
        .content
    )

    # Remove <think> blocks if model outputs them
    if "</think>" in answer:
        answer = answer.split("</think>")[-1].strip()

    return answer


# =========================
# Main Program
# =========================

if __name__ == "__main__":

    question = input(
        "Ask a question: "
    )

    try:

        answer = ask_question(
            question
        )

        print("\nAnswer:\n")
        print(answer)

    except Exception as e:

        print("\nError:\n")
        print(e)