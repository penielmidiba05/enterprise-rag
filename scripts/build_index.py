import argparse
import logging
import time
from pathlib import Path

from src.rag.config import load_config
from src.rag.ingestion.chunker import chunk_pages
from src.rag.ingestion.indexer import Embedder, build_index
from src.rag.ingestion.ocr import ocr_page
from src.rag.ingestion.parsers import load_corpus

logger = logging.getLogger(__name__)


def main(config_path: str, device: str | None) -> None:
    logging.basicConfig(level=logging.INFO, format="%(asctime)s | %(levelname)-8s | %(message)s")
    logging.getLogger("httpx").setLevel(logging.WARNING)
    cfg = load_config(config_path)

    pages = load_corpus(Path(cfg["corpus_dir"]), ocr_fn=ocr_page)
    chunks = chunk_pages(pages, cfg["chunk_size"], cfg["chunk_overlap"])
    logger.info("%d pages, %d chunks", len(pages), len(chunks))

    embedder = Embedder(cfg["embedding_model"], device=device)
    start = time.perf_counter()
    build_index(chunks, embedder, Path(cfg["index_dir"]))
    logger.info("Index construit sur %s en %.1f s", embedder.device, time.perf_counter() - start)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Construit l'index du corpus.")
    parser.add_argument("--config", default="configs/rag.yaml")
    parser.add_argument(
        "--device", default=None, help="cuda ou cpu (par défaut : cuda si disponible)"
    )
    args = parser.parse_args()
    main(args.config, args.device)
