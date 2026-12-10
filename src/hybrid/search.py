"""Three retrievers over the same chunks: BM25, vector (cosine), and hybrid (Reciprocal Rank Fusion)."""
import re
from dataclasses import dataclass

import numpy as np
from rank_bm25 import BM25Okapi

from docsqa.chunking import Chunk, load_docs
from docsqa.embeddings import embed_query, embed_texts

TOKEN = re.compile(r"[a-z0-9_]+(?:[.\-][a-z0-9_]+)*")


def tokenize(text: str) -> list[str]:
    """Lowercase word tokens. Keeps identifiers like auth.token_ttl and x-quill-signature whole,
    and also adds their parts, so 'token_ttl' matches 'auth.token_ttl'."""
    tokens = []
    for tok in TOKEN.findall(text.lower()):
        tokens.append(tok)
        parts = re.split(r"[._\-]", tok)
        if len(parts) > 1:
            tokens.extend(p for p in parts if p)
    return tokens


@dataclass
class Result:
    chunk: Chunk
    score: float


class Index:
    def __init__(self, chunks: list[Chunk]):
        self.chunks = chunks
        docs = [f"{c.title} {c.section}\n{c.text}" for c in chunks]
        self.bm25 = BM25Okapi([tokenize(d) for d in docs])
        vecs = np.array(embed_texts(docs))
        self.vectors = vecs / np.linalg.norm(vecs, axis=1, keepdims=True)

    @classmethod
    def from_dir(cls, docs_dir: str) -> "Index":
        return cls(load_docs(docs_dir))

    def bm25_search(self, query: str, k: int) -> list[Result]:
        scores = self.bm25.get_scores(tokenize(query))
        order = np.argsort(-scores)[:k]
        return [Result(self.chunks[i], float(scores[i])) for i in order]

    def vector_search(self, query: str, k: int) -> list[Result]:
        q = np.asarray(embed_query(query))
        scores = self.vectors @ (q / np.linalg.norm(q))
        order = np.argsort(-scores)[:k]
        return [Result(self.chunks[i], float(scores[i])) for i in order]

    def hybrid_search(self, query: str, k: int, rrf_k: int = 60, pool: int = 20) -> list[Result]:
        """Reciprocal Rank Fusion: score = sum over retrievers of 1 / (rrf_k + rank)."""
        fused: dict[int, float] = {}
        for results in (self.bm25_search(query, pool), self.vector_search(query, pool)):
            for rank, r in enumerate(results, start=1):
                idx = self.chunks.index(r.chunk)
                fused[idx] = fused.get(idx, 0.0) + 1.0 / (rrf_k + rank)
        order = sorted(fused, key=fused.get, reverse=True)[:k]
        return [Result(self.chunks[i], fused[i]) for i in order]
