import logging
import re
from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path

import docx
import pymupdf

logger = logging.getLogger(__name__)

MIN_CHARS = 50  # en dessous, la page est considérée comme scannée
PART_CHARS = 3000  # taille d'une « partie » pour les fichiers sans pages (DOCX, TXT)


@dataclass
class Page:
    """Le texte d'une page (ou d'une partie) d'un document, avec sa provenance."""

    doc_id: str
    page: int
    text: str
    ocr: bool = False


def clean_text(text: str) -> str:
    """Recolle les mots coupés en fin de ligne et normalise les espaces."""
    text = re.sub(r"(\w)-\n(\w)", r"\1\2", text)
    return re.sub(r"\s+", " ", text).strip()


def parse_pdf(path: Path, ocr_fn: Callable | None = None) -> list[Page]:
    """Lit un PDF page par page ; envoie les pages presque vides à l'OCR."""
    pages = []
    with pymupdf.open(path) as pdf:
        for number, pdf_page in enumerate(pdf, start=1):
            text = pdf_page.get_text("text")
            used_ocr = False
            if len(text.strip()) < MIN_CHARS and ocr_fn is not None:
                text = ocr_fn(pdf_page)
                used_ocr = True
            pages.append(Page(path.name, number, clean_text(text), used_ocr))
    return pages


def split_into_parts(doc_id: str, text: str) -> list[Page]:
    """Découpe un texte sans pages en « parties » d'environ PART_CHARS caractères."""
    parts, current = [], ""
    for paragraph in text.split("\n"):
        if current and len(current) + len(paragraph) > PART_CHARS:
            parts.append(current)
            current = ""
        current += paragraph + "\n"
    if current.strip():
        parts.append(current)
    return [Page(doc_id, i, clean_text(p)) for i, p in enumerate(parts, start=1)]


def parse_docx(path: Path) -> list[Page]:
    document = docx.Document(path)
    return split_into_parts(path.name, "\n".join(p.text for p in document.paragraphs))


def parse_txt(path: Path) -> list[Page]:
    return split_into_parts(path.name, path.read_text(encoding="utf-8", errors="replace"))


def load_corpus(corpus_dir: Path, ocr_fn: Callable | None = None) -> list[Page]:
    """Lit tous les documents du dossier et renvoie les pages non vides."""
    pages = []
    for path in sorted(Path(corpus_dir).iterdir()):
        suffix = path.suffix.lower()
        if suffix == ".pdf":
            doc_pages = parse_pdf(path, ocr_fn)
        elif suffix == ".docx":
            doc_pages = parse_docx(path)
        elif suffix == ".txt":
            doc_pages = parse_txt(path)
        else:
            logger.warning("Fichier ignoré (format non géré) : %s", path.name)
            continue
        n_ocr = sum(p.ocr for p in doc_pages)
        logger.info("%s : %d pages, dont %d par OCR", path.name, len(doc_pages), n_ocr)
        pages += [p for p in doc_pages if p.text]
    return pages
