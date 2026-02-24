from fastapi import FastAPI, File, UploadFile
from extractor import extract_text_from_pdf

app = FastAPI()

@app.post("/extract/")
async def extract_pdf(file: UploadFile = File(...)):
    pdf_bytes = await file.read()
    extracted_text = extract_text_from_pdf(pdf_bytes)
    
    return {
        "filename": file.filename,
        "extracted_text": extracted_text
    }
