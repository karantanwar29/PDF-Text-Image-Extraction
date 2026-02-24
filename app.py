import streamlit as st
import requests

st.title("📄 PDF Text & Image Extractor")

uploaded_file = st.file_uploader("Upload a PDF", type=["pdf"])

if uploaded_file is not None:
    files = {"file": uploaded_file.getvalue()}

    response = requests.post(
        "http://127.0.0.1:8000/extract/",
        files={"file": uploaded_file}
    )

    if response.status_code == 200:
        data = response.json()
        st.success("Extraction Completed ✅")
        st.text_area("Extracted Text", data["extracted_text"], height=400)
    else:
        st.error("Something went wrong ❌")