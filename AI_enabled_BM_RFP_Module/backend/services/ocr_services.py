#This is the file for the reading OCR image in the pdf file

import pytesseract
from PIL import Image

def ocr_image(path):
    # open the image file
    img = Image.open(path)
    # convert the image to text using pytesseract library.
    text = pytesseract.image_to_string(img)
    # return the text   
    return text
# This code is used to - convert the OCR images in the pdf file  to text.
# Converts images to text
# Used when PDF is scanned and images are present in the pdf file.  