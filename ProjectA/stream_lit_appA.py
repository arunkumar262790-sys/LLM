import streamlit as st
import requests

st.title("My First Chatbot")

question = st.text_input(
    "Enter your question"
)

if st.button("Ask"):

    payload = {
        "message": question
    }

    response = requests.post(
        "http://127.0.0.1:8000/chat",
        json=payload
    )

    answer = response.json()["answer"]

    st.success(answer)