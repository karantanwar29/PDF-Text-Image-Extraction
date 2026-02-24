import fitz
import pytesseract
from PIL import Image
import io

def extract_text_from_pdf(pdf_file):
    doc=fitz.open(stream=pdf_file,filetype="pdf")
    full_text=""

    for page_number in range(len(doc)):
        page=doc[page_number]

        #Extract normal text
        text=page.get_text()
        full_text+=text

        #Extract images

        image_list=page.get_images(full=True)

        for img_index,img in enumerate(image_list):
            xref= img[0]
            base_image =doc.extract_image(xref)
            image_bytes=base_image["image"]

            image= Image.open(io.BytesIO(image_bytes))

            #ocr on image

            ocr_text=pytesseract.image_to_string(image)
            full_text+="\n"+ocr_text
    
    return full_text
