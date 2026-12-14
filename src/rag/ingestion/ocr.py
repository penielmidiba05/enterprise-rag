import io

import pymupdf
import pytesseract
from PIL import Image


def ocr_page(page: pymupdf.Page, dpi: int = 300, lang: str = "fra") -> str:
    """Transforme une page PDF scannée en texte avec Tesseract."""
    pix = page.get_pixmap(dpi=dpi)
    image = Image.open(io.BytesIO(pix.tobytes("png")))
    return pytesseract.image_to_string(image, lang=lang)
