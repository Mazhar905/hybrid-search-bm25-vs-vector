# Hybrid vs vector vs BM25

18 chunks. Same chunks and embeddings for every method.

### Paraphrased questions (26 queries)

| Method | hit@1 | hit@3 | hit@5 | MRR | Wrong at rank 1 |
|---|---|---|---|---|---|
| vector | 80.8% | 100.0% | 100.0% | 0.878 | q10, q17, q19, q21, q23 |
| bm25 | 88.5% | 100.0% | 100.0% | 0.942 | q03, q10, q16 |
| hybrid | 96.2% | 100.0% | 100.0% | 0.974 | q10 |

### Keyword / identifier queries (12 queries)

| Method | hit@1 | hit@3 | hit@5 | MRR | Wrong at rank 1 |
|---|---|---|---|---|---|
| vector | 41.7% | 66.7% | 83.3% | 0.565 | k01, k04, k07, k08, k09, k10, k11 |
| bm25 | 91.7% | 100.0% | 100.0% | 0.958 | k10 |
| hybrid | 75.0% | 100.0% | 100.0% | 0.861 | k01, k10, k11 |
