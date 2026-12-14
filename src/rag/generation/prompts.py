from src.rag.ingestion.chunker import Chunk

SYSTEM_PROMPT = (
    "Tu es un assistant documentaire. Tu réponds en français, uniquement à partir des "
    "extraits fournis. Après chaque information, cite sa source entre crochets au format "
    "[document, p. X]. Si les extraits ne contiennent pas la réponse, réponds exactement : "
    "« Je ne trouve pas cette information dans les documents. » N'invente jamais."
)


def build_prompt(question: str, retrieved: list[tuple[Chunk, float]]) -> str:
    """Assemble les extraits retrouvés et la question en un seul prompt."""
    blocks = [f"[{chunk.doc_id}, p. {chunk.page}]\n{chunk.text}" for chunk, _score in retrieved]
    context = "\n\n---\n\n".join(blocks)
    return f"Extraits des documents :\n\n{context}\n\nQuestion : {question}\n\nRéponse :"
