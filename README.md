# PDF Text & Image Extraction Project

This project extracts text from PDFs, including text embedded in images (OCR). It features a FastAPI backend for PDF upload and a Streamlit frontend for easy interaction.

## Features

- Extracts text from PDF pages.
- Uses OCR (Tesseract) to extract text from images inside PDFs.
- FastAPI backend for PDF upload and text extraction.
- Streamlit frontend for user-friendly interaction.

## How to Run

1. Install dependencies:
  pip install pymupdf pytesseract pillow fastapi uvicorn streamlit python-multipart requests

  
2. Run the FastAPI backend:  
 
 uvicorn main:app --reload

3. In another terminal, run the Streamlit app: 
 streamlit run app.py

4. Upload a PDF via the Streamlit interface and see the extracted text