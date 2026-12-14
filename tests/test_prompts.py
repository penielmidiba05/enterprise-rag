from src.rag.generation.prompts import build_prompt
from src.rag.ingestion.chunker import Chunk


def test_prompt_contains_sources_and_question():
    retrieved = [
        (Chunk("a.pdf#p3#c0", "a.pdf", 3, "texte un"), 0.9),
        (Chunk("b.pdf#p7#c1", "b.pdf", 7, "texte deux"), 0.8),
    ]
    prompt = build_prompt("Quelle est la regle ?", retrieved)
    assert "[a.pdf, p. 3]" in prompt
    assert "[b.pdf, p. 7]" in prompt
    assert prompt.index("texte un") < prompt.index("texte deux")
    assert prompt.rstrip().endswith("Réponse :")
    assert "Quelle est la regle ?" in prompt
