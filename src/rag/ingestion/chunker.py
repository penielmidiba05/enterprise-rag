from dataclasses import dataclass

from src.rag.ingestion.parsers import Page


@dataclass
class Chunk:
    """Un morceau de texte indexé, qui garde sa provenance pour les citations."""

    chunk_id: str
    doc_id: str
    page: int
    text: str


def chunk_pages(pages: list[Page], size: int = 250, overlap: int = 30) -> list[Chunk]:
    """Découpe chaque page en morceaux de `size` mots, avec `overlap` mots répétés."""
    if not 0 <= overlap < size:
        raise ValueError(f"il faut 0 <= overlap < size, reçu overlap={overlap}, size={size}")
    step = size - overlap
    chunks = []
    for page in pages:
        words = page.text.split()
        for k, start in enumerate(range(0, len(words), step)):
            piece = words[start : start + size]
            chunk_id = f"{page.doc_id}#p{page.page}#c{k}"
            chunks.append(Chunk(chunk_id, page.doc_id, page.page, " ".join(piece)))
            if start + size >= len(words):
                break
    return chunks
