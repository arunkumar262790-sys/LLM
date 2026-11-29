import streamlit as st
import requests

st.title("Calculator App")

num1 = st.number_input("Enter First Number")
num2 = st.number_input("Enter Second Number")

operation = st.selectbox(
    "Select Operation",
    ["add", "subtract", "multiply", "divide"]
)

if st.button("Calculate"):

    payload = {
        "num1": num1,
        "num2": num2,
        "operation": operation
    }

    response = requests.post(
        "http://127.0.0.1:8002/calculate",
        json=payload
    )

    result = response.json()

    if "result" in result:
        st.success(
            f"Result = {result['result']}"
        )
    else:
        st.error(
            result.get("error", "Unknown Error")
        )