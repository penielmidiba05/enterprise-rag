import argparse
import time
from pathlib import Path

from src.rag.config import load_config
from src.rag.generation.llm_client import make_client
from src.rag.generation.prompts import SYSTEM_PROMPT, build_prompt
from src.rag.ingestion.indexer import Embedder, load_index, search


def main(question: str, config_path: str) -> None:
    cfg = load_config(config_path)
    index, chunks = load_index(Path(cfg["index_dir"]))
    embedder = Embedder(cfg["embedding_model"])
    client = make_client(cfg["llm"])

    start = time.perf_counter()
    retrieved = search(question, index, chunks, embedder, k=cfg["top_k"])
    t_search = time.perf_counter() - start

    start = time.perf_counter()
    answer = client.generate(build_prompt(question, retrieved), system=SYSTEM_PROMPT)
    t_generation = time.perf_counter() - start

    print(f"\nQuestion : {question}\n\nRéponse :\n{answer}\n\nExtraits utilisés :")
    for chunk, score in retrieved:
        print(f"  {score:.3f}  {chunk.doc_id}, p. {chunk.page}  — {chunk.text[:90]}…")
    print(f"\nRecherche : {t_search * 1000:.0f} ms · Génération : {t_generation:.1f} s")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Pose une question au corpus.")
    parser.add_argument("question")
    parser.add_argument("--config", default="configs/rag.yaml")
    args = parser.parse_args()
    main(args.question, args.config)
