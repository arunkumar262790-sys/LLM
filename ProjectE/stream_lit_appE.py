import streamlit as st
import requests

st.title("Student Grade Calculator")

english = st.number_input(
    "English Marks",
    min_value=0,
    max_value=100
)

maths = st.number_input(
    "Maths Marks",
    min_value=0,
    max_value=100
)

science = st.number_input(
    "Science Marks",
    min_value=0,
    max_value=100
)

if st.button("Calculate Grade"):

    payload = {
        "english": english,
        "maths": maths,
        "science": science
    }

    response = requests.post(
        "http://127.0.0.1:8004/grade",
        json=payload
    )

    result = response.json()

    st.success(
        f"Total = {result['total']}"
    )

    st.success(
        f"Percentage = {result['percentage']}"
    )

    st.success(
        f"Grade = {result['grade']}"
    )