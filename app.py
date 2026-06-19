import streamlit as st
import os
from ingest import ingest_pdf
from chat import ask_question

st.title("RAG Chatbot")

uploaded_file = st.file_uploader(
    "Upload a PDF",
    type=["pdf"]
)

if uploaded_file:

    st.write(uploaded_file.name)

    if st.button("Process PDF"):

        os.makedirs("uploads", exist_ok=True)

        file_path = os.path.join(
            "uploads",
            uploaded_file.name
        )

        with open(file_path, "wb") as file:
            file.write(uploaded_file.read())

        ingest_pdf(file_path)

        st.success("PDF processed successfully!")
        st.write(file_path)

question = st.text_input(
    "Ask a question"
)

if st.button("Submit"):

    answer = ask_question(question)

    st.write(answer)