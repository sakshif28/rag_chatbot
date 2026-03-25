import streamlit as st
import requests
import os

st.set_page_config(page_title="RAG Chatbot", layout="wide")

BACKEND_URL = "http://localhost:8000"

st.title("🦜🔗 RAG Chatbot with PGVector & Gemini")

# Sidebar for PDF upload
with st.sidebar:
    st.header("Upload PDF")
    uploaded_file = st.file_uploader("Choose a PDF", type="pdf")
    if uploaded_file:
        if st.button("Process PDF"):
            files = {"file": uploaded_file.getvalue()}
            response = requests.post(f"{BACKEND_URL}/upload-pdf", files=files)
            if response.status_code == 200:
                st.success("PDF processed successfully!")
            else:
                st.error(f"Error: {response.text}")

# Chat interface
if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Ask a question about the documents"):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            response = requests.post(f"{BACKEND_URL}/chat", json={"query": prompt})
            if response.status_code == 200:
                try:
                    answer = response.json()["response"]
                except:
                    answer = "Error parsing response."
                st.markdown(answer)
                st.session_state.messages.append({"role": "assistant", "content": answer})
            else:
                st.error(f"Error {response.status_code}: {response.text}")
