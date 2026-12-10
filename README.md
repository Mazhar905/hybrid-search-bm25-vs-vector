# Hybrid search: BM25 + vector vs vector-only

Does adding keyword search (BM25) to vector search actually help a RAG system? This repo measures it on a fixed question set instead of guessing.

![hit@1 by method](assets/hit-at-1.png)

## The problem

Vector search is good at meaning ("how long do tokens last?") but weak at exact strings that matter in technical docs: config keys, header names, CLI commands, error codes. BM25 is the opposite. Hybrid search runs both and merges the rankings. The question is how much it helps, and where.

## How it works

```mermaid
flowchart LR
    Q[Query] --> B[BM25<br/>rank_bm25, identifier-aware tokenizer]
    Q --> V[Vector<br/>bge-small-en-v1.5, cosine]
    B -->|top 20| F[Reciprocal Rank Fusion<br/>score = Σ 1 / 60 + rank]
    V -->|top 20| F
    F --> R[Top-k chunks]
```

- **Same chunks for every method**: the 12-page synthetic Quillstack docs, split by `##` heading with the chunker from the [docs Q&A bot](https://github.com/Mazhar905/rag-docs-qa-citations) (18 chunks).
- **BM25** (`rank_bm25`): the tokenizer keeps identifiers whole (`auth.token_ttl`, `x-quill-signature`) and also indexes their parts, so both `token_ttl` and `signature` match.
- **Vector**: `BAAI/bge-small-en-v1.5` embeddings with fastembed, exact cosine search.
- **Hybrid**: Reciprocal Rank Fusion (RRF, k = 60) of the top 20 from each. RRF uses ranks only, so the two score scales never need to be normalised.

## Results

Two query sets:

- **Paraphrased questions** (26): the natural-language questions from the [RAG eval harness](https://github.com/Mazhar905/rag-eval-harness).
- **Keyword / identifier queries** (12): short queries such as `X-Quill-Signature`, `QUILL_INDEXER_INTERVAL` or `quillstackd reindex`.

| Query set | Method | hit@1 | hit@3 | hit@5 | MRR |
|---|---|---|---|---|---|
| Paraphrased (26) | vector | 80.8% | 100.0% | 100.0% | 0.878 |
| | bm25 | 88.5% | 100.0% | 100.0% | 0.942 |
| | **hybrid** | **96.2%** | 100.0% | 100.0% | **0.974** |
| Keyword (12) | vector | 41.7% | 66.7% | 83.3% | 0.565 |
| | **bm25** | **91.7%** | 100.0% | 100.0% | **0.958** |
| | hybrid | 75.0% | 100.0% | 100.0% | 0.861 |

Per-query misses are in [`results/comparison.md`](results/comparison.md).

**What this shows**

- On natural questions, hybrid put the right page first most often (25 of 26), ahead of both single methods.
- On exact identifiers, vector-only struggled (right page first in only 5 of 12). Hybrid fixed most of that, but plain BM25 was still better at rank 1, because RRF gives the vector ranking equal weight even when it is clearly wrong.
- At k = 3 and above, hybrid and BM25 both found every page. For a RAG bot that sends the top 5 chunks to the model, the gain is mainly in ranking, not recall.

**Limits (read before quoting these numbers)**

- The corpus is tiny (18 chunks) and synthetic, and the query sets are small (26 and 12). A difference of one query is 4 to 8 points. Treat this as directional.
- The keyword queries were written by looking at the docs, which favours BM25.
- No tuning: RRF k = 60 and pool = 20 are the common defaults. A weighted fusion, or routing identifier-looking queries to BM25, would likely close the keyword gap. That is the obvious next experiment.

## Run it

```bash
git clone https://github.com/Mazhar905/hybrid-search-bm25-vs-vector.git
cd hybrid-search-bm25-vs-vector
pip install -e ".[dev]"

python -m hybrid.compare     # prints the tables, writes results/
python scripts/plot.py       # redraws the chart
pytest -q
```

No API key and no database are needed. The embedding model (about 130 MB) downloads on first run.

## License

MIT
