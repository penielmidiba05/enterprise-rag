"""Transforme un PDF « texte » en PDF scanné (pages en images), pour tester l'OCR."""

import argparse
from pathlib import Path

import pymupdf


def simulate_scan(src: Path, dst: Path, dpi: int = 200) -> int:
    """Rend chaque page en image en niveaux de gris ; renvoie le nombre de pages."""
    with pymupdf.open(src) as doc, pymupdf.open() as out:
        for page in doc:
            pix = page.get_pixmap(dpi=dpi, colorspace=pymupdf.csGRAY)
            new_page = out.new_page(width=page.rect.width, height=page.rect.height)
            new_page.insert_image(new_page.rect, pixmap=pix)
        out.save(dst)
        return len(doc)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("src", type=Path)
    parser.add_argument("dst", type=Path)
    args = parser.parse_args()
    n = simulate_scan(args.src, args.dst)
    print(f"{args.dst.name} : {n} pages converties en images")
