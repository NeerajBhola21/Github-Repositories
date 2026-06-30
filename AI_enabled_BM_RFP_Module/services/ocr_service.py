# services/ocr_service.py

# this file tells the system about the file path for OCR  images uploaded / extracted

import pytesseract
from PIL import Image

def extract_text_from_image(image_path):
    return pytesseract.image_to_string(Image.open(image_path))
    