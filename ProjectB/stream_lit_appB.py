import streamlit as st
import requests

st.title("Gemini Chatbot")

question = st.text_input(
    "Ask a question"
)

if st.button("Ask"):

    payload = {
        "message": question
    }

    response = requests.post(
        "http://127.0.0.1:8001/chat",
        json=payload
    )

    answer = response.json()["answer"]

    st.write(answer)