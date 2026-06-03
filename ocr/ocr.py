import platform
import pytesseract
import pdfplumber
import tempfile
from PIL import Image


# -----------------------------
# CROSS PLATFORM TESSERACT PATH
# -----------------------------
system = platform.system()

if system == "Windows":
    pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

elif system == "Darwin":  # Mac
    pytesseract.pytesseract.tesseract_cmd = "/opt/homebrew/bin/tesseract"

else:  # Linux (optional)
    pytesseract.pytesseract.tesseract_cmd = "/usr/bin/tesseract"


# -----------------------------
# IMAGE OCR
# -----------------------------
def extract_text_from_image(image):
    return pytesseract.image_to_string(image)


# -----------------------------
# PDF OCR
# -----------------------------
def extract_text_from_pdf(uploaded_file):

    text = ""

    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
        tmp.write(uploaded_file.read())
        pdf_path = tmp.name

    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"

    return text