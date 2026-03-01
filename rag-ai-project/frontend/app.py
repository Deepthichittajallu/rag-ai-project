import streamlit as st
import requests
import os

API_URL = os.getenv("API_URL", "http://api:8000")

st.set_page_config(page_title="Document Q&A", layout="wide")
st.title("Document Question Answering (Gemini Batched)")

# -------------------------
# Upload
# -------------------------
st.header("Upload Document")
uploaded_file = st.file_uploader("Upload PDF / TXT / DOCX", type=["pdf", "txt", "docx"])

if uploaded_file:
    files = {"file": uploaded_file.getvalue()}
    response = requests.post(f"{API_URL}/upload", files={"file": uploaded_file})
    if response.ok:
        doc = response.json()
        st.success(f"Uploaded: {doc['filename']}")
        st.session_state["document_id"] = doc["document_id"]
    else:
        st.error("Upload failed")

# -------------------------
# Ask Question
# -------------------------
if "document_id" in st.session_state:
    st.header("Ask Question")
    question = st.text_input("Enter your question")

    if st.button("Ask"):
        payload = {
            "document_ids": [st.session_state["document_id"]],
            "question": question,
            "session_id": st.session_state.get("session_id")
        }

        res = requests.post(f"{API_URL}/ask", json=payload)

        if res.ok:
            data = res.json()
            st.session_state["session_id"] = data["session_id"]

            st.subheader("Answer")
            st.write(data["answer"])

            st.subheader("Source Chunks")
            for src in data["source_chunks"]:
                st.code(src["text"])

            st.caption(f"Batch size: {data['batch_size']}")
        else:
            st.error("Error getting answer")

# -------------------------
# Export PDF
# -------------------------
if "session_id" in st.session_state:
    st.header("Export Conversation")
    # if st.button("Download PDF"):
    #     pdf = requests.get(f"{API_URL}/session/{st.session_state['session_id']}/export")
    #     st.download_button(
    #         "Download session PDF",
    #         pdf.content,
    #         file_name=f"session_{st.session_state['session_id']}.pdf",
    #         mime="application/pdf"
    #     )
    pdf = requests.get(f"{API_URL}/session/{st.session_state['session_id']}/export")
    st.download_button(
        "Download session PDF",
        pdf.content,
        file_name=f"session_{st.session_state['session_id']}.pdf",
        mime="application/pdf"
  )
