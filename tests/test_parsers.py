import pymupdf

from src.rag.ingestion.parsers import clean_text, parse_pdf, split_into_parts


def make_pdf(path, pages):
    """Crée un PDF de test ; une chaîne vide donne une page sans texte (comme un scan)."""
    document = pymupdf.open()
    for text in pages:
        page = document.new_page()
        if text:
            page.insert_text((72, 72), text)
    document.save(path)
    document.close()


TEXT = "La vitesse maximale autorisee sur cette section est de quatre-vingts kilometres."


def test_text_page_is_read_without_ocr(tmp_path):
    path = tmp_path / "doc.pdf"
    make_pdf(path, [TEXT])
    pages = parse_pdf(path, ocr_fn=lambda page: "ne doit pas etre appele")
    assert len(pages) == 1
    assert pages[0].doc_id == "doc.pdf"
    assert pages[0].page == 1
    assert "vitesse maximale" in pages[0].text
    assert pages[0].ocr is False


def test_empty_page_goes_to_ocr(tmp_path):
    path = tmp_path / "scan.pdf"
    make_pdf(path, [TEXT, ""])
    pages = parse_pdf(path, ocr_fn=lambda page: "texte reconnu par OCR")
    assert pages[1].page == 2
    assert pages[1].ocr is True
    assert pages[1].text == "texte reconnu par OCR"


def test_clean_text_joins_hyphenated_words():
    assert clean_text("mainte-\nnance   du\n\nmateriel") == "maintenance du materiel"


def test_split_into_parts_keeps_all_text():
    text = "\n".join(f"Paragraphe {i} " + "mot " * 100 for i in range(20))
    parts = split_into_parts("note.txt", text)
    assert len(parts) > 1
    assert [p.page for p in parts] == list(range(1, len(parts) + 1))
    assert sum(p.text.count("Paragraphe") for p in parts) == 20
