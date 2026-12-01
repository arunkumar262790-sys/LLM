import streamlit as st
import requests

st.title("System Utilization Dashboard")

if st.button("Get Utilization"):

    response = requests.get(
        "http://127.0.0.1:8005/utilization"
    )

    result = response.json()

    st.metric(
        "CPU Usage %",
        result["cpu_usage"]
    )

    st.metric(
        "Memory Usage %",
        result["memory_usage"]
    )

    st.metric(
        "Disk Usage %",
        result["disk_usage"]
    )