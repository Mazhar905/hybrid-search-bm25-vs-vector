import pytest

from hybrid.search import Index, tokenize


def test_tokenize_keeps_identifiers_and_parts():
    toks = tokenize("Set auth.token_ttl and X-Quill-Signature")
    assert "auth.token_ttl" in toks and "token" in toks and "ttl" in toks
    assert "x-quill-signature" in toks and "signature" in toks


@pytest.fixture(scope="module")
def index():
    return Index.from_dir("docs")


def test_bm25_finds_exact_identifier(index):
    assert index.bm25_search("X-Quill-Signature", 1)[0].chunk.page == "08-webhooks.md"


def test_hybrid_returns_k_unique_chunks(index):
    res = index.hybrid_search("how long do tokens last", 5)
    assert len(res) == 5
    assert len({id(r.chunk) for r in res}) == 5
    assert res[0].score >= res[-1].score
