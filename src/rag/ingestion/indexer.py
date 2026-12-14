import json
from dataclasses import asdict
from pathlib import Path

import faiss
import numpy as np
import torch
from sentence_transformers import SentenceTransformer

from src.rag.ingestion.chunker import Chunk


def default_device() -> str:
    return "cuda" if torch.cuda.is_available() else "cpu"


class Embedder:
    """Transforme des textes en vecteurs normalisés avec un modèle de la famille E5."""

    def __init__(self, model_name: str, device: str | None = None):
        self.device = device or default_device()
        self.model = SentenceTransformer(model_name, device=self.device)

    def embed_passages(self, texts: list[str], batch_size: int = 64) -> np.ndarray:
        vectors = self.model.encode(
            [f"passage: {t}" for t in texts],
            batch_size=batch_size,
            normalize_embeddings=True,
            convert_to_numpy=True,
            show_progress_bar=True,
        )
        return vectors.astype("float32")

    def embed_query(self, question: str) -> np.ndarray:
        vector = self.model.encode(
            [f"query: {question}"], normalize_embeddings=True, convert_to_numpy=True
        )
        return vector.astype("float32")


def build_index(chunks: list[Chunk], embedder: Embedder, index_dir: Path) -> None:
    """Calcule les vecteurs de tous les chunks et sauvegarde l'index et les chunks."""
    vectors = embedder.embed_passages([c.text for c in chunks])
    index = faiss.IndexFlatIP(vectors.shape[1])
    index.add(vectors)

    index_dir = Path(index_dir)
    index_dir.mkdir(parents=True, exist_ok=True)
    faiss.write_index(index, str(index_dir / "faiss.index"))
    with open(index_dir / "chunks.jsonl", "w", encoding="utf-8") as f:
        for chunk in chunks:
            f.write(json.dumps(asdict(chunk), ensure_ascii=False) + "\n")


def load_index(index_dir: Path) -> tuple[faiss.Index, list[Chunk]]:
    index_dir = Path(index_dir)
    index = faiss.read_index(str(index_dir / "faiss.index"))
    with open(index_dir / "chunks.jsonl", encoding="utf-8") as f:
        chunks = [Chunk(**json.loads(line)) for line in f]
    return index, chunks


def search(
    question: str, index: faiss.Index, chunks: list[Chunk], embedder: Embedder, k: int = 5
) -> list[tuple[Chunk, float]]:
    """Renvoie les k chunks les plus proches de la question, avec leur score de similarité."""
    scores, ids = index.search(embedder.embed_query(question), k)
    return [(chunks[i], float(s)) for i, s in zip(ids[0], scores[0], strict=True) if i != -1]
