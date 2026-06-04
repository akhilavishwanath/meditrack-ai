import platform
import pytesseract
import pdfplumber
import tempfile


# -----------------------------
# TESSERACT CONFIG
# -----------------------------
def get_tesseract_path():
    system = platform.system()

    if system == "Windows":
        return r"C:\Program Files\Tesseract-OCR\tesseract.exe"
    elif system == "Darwin":
        return "/opt/homebrew/bin/tesseract"
    else:
        return "/usr/bin/tesseract"


TESSERACT_PATH = get_tesseract_path()

pytesseract.pytesseract.tesseract_cmd = TESSERACT_PATH  # pragma: no cover
_ = pytesseract.pytesseract.tesseract_cmd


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
