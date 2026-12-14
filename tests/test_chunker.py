import pytest

from src.rag.ingestion.chunker import chunk_pages
from src.rag.ingestion.parsers import Page


def page_of(n_words, doc="doc.pdf", number=1):
    return Page(doc, number, " ".join(f"m{i}" for i in range(n_words)))


def test_short_page_gives_one_chunk():
    chunks = chunk_pages([page_of(10)], size=250, overlap=30)
    assert len(chunks) == 1
    assert chunks[0].text.split() == [f"m{i}" for i in range(10)]


def test_overlap_repeats_words():
    chunks = chunk_pages([page_of(25)], size=10, overlap=3)
    first, second = chunks[0].text.split(), chunks[1].text.split()
    assert first[-3:] == second[:3]


def test_every_word_is_covered():
    chunks = chunk_pages([page_of(47)], size=10, overlap=3)
    covered = {w for c in chunks for w in c.text.split()}
    assert covered == {f"m{i}" for i in range(47)}


def test_chunks_keep_their_page_and_unique_ids():
    chunks = chunk_pages([page_of(30, number=4), page_of(30, number=5)], size=10, overlap=2)
    assert {c.page for c in chunks} == {4, 5}
    assert len({c.chunk_id for c in chunks}) == len(chunks)


def test_invalid_overlap_raises():
    with pytest.raises(ValueError):
        chunk_pages([page_of(10)], size=10, overlap=10)
