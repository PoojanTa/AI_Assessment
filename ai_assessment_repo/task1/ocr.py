import io
from typing import Optional
from PIL import Image
import pytesseract

def _pil_from_bytes(b: bytes):
    return Image.open(io.BytesIO(b)).convert('RGB')

def ocr_image(image_bytes: bytes) -> str:
    """OCR an image bytes. Uses pytesseract (Tesseract required on system).
    Returns extracted raw text (minimal cleaning)."""
    img = _pil_from_bytes(image_bytes)
    # Basic preprocessing: convert to grayscale and thresholding can be added
    text = pytesseract.image_to_string(img, lang='eng')
    # Basic cleanup
    text = text.replace('\r', '\n')
    text = '\n'.join([ln.strip() for ln in text.splitlines() if ln.strip()])
    return text

# Optional: hooks for AWS Textract or GCP Document AI (templates)
def ocr_using_textract_placeholder(...):
    raise NotImplementedError("AWS Textract connector template. Use boto3 and AWS credentials.")

def ocr_using_docai_placeholder(...):
    raise NotImplementedError("GCP Document AI connector template. Use google-cloud-documentai.")