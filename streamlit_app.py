import streamlit as st
import requests

st.title("Monday.com AI Business Intelligence Agent")

query = st.text_input("Ask a founder-level business question")

if st.button("Analyze"):
    response = requests.post(
        "http://127.0.0.1:8000/chat",
        json={"message": query}
    )

    data = response.json()

    st.subheader("Insight")
    st.write(data.get("insight"))

    st.subheader("Data Quality Note")
    st.write(data.get("data_quality_note"))

    st.subheader("Tool Call Trace")
    st.json(data.get("tool_trace"))