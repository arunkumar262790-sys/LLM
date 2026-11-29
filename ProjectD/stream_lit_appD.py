import streamlit as st
import requests

st.title("Temperature Converter")

temperature = st.number_input(
    "Enter Temperature"
)

conversion = st.selectbox(
    "Select Conversion",
    ["C_to_F", "F_to_C"]
)

if st.button("Convert"):

    payload = {
        "temperature": temperature,
        "conversion": conversion
    }

    response = requests.post(
        "http://127.0.0.1:8003/convert",
        json=payload
    )

    result = response.json()

    st.write("Response:", result)

    if "result" in result:

        st.success(
            f"Converted Value = {result['result']}"
        )

    elif "error" in result:

        st.error(
            result["error"]
        )

    else:

        st.error(
            f"Unexpected Response: {result}"
        )