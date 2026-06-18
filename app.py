import streamlit as st
from chat import ask_question

st.title("RAG Chatbot")

question = st.text_input(
    "Ask a question"
)

if st.button("Submit"):

    answer = ask_question(question)

    st.write(answer)