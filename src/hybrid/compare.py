"""Compare retrievers on the eval sets: python -m hybrid.compare --docs <docs dir>"""
import argparse
import json
from pathlib import Path

from .search import Index

METHODS = ("vector", "bm25", "hybrid")
KS = (1, 3, 5)


def load(path: str) -> list[dict]:
    rows = [json.loads(l) for l in Path(path).read_text().splitlines() if l.strip()]
    return [r for r in rows if r.get("expected_pages")]  # skip questions with no answer in the docs


def evaluate(index: Index, cases: list[dict], k_max: int = 5) -> dict:
    out = {}
    for method in METHODS:
        search = getattr(index, f"{method}_search")
        hits = {k: 0 for k in KS}
        rr_total = 0.0
        misses = []
        for case in cases:
            pages = [r.chunk.page for r in search(case["question"], k_max)]
            rank = next((i for i, p in enumerate(pages, 1) if p in case["expected_pages"]), None)
            for k in KS:
                hits[k] += bool(rank and rank <= k)
            rr_total += 1 / rank if rank else 0
            if rank != 1:
                misses.append(case["id"])
        n = len(cases)
        out[method] = {**{f"hit@{k}": hits[k] / n for k in KS}, "mrr": rr_total / n, "misses_at_1": misses}
    return out


def table(name: str, res: dict, n: int) -> str:
    lines = [f"### {name} ({n} queries)\n", "| Method | hit@1 | hit@3 | hit@5 | MRR | Wrong at rank 1 |",
             "|---|---|---|---|---|---|"]
    for m in METHODS:
        r = res[m]
        lines.append(f"| {m} | {r['hit@1']:.1%} | {r['hit@3']:.1%} | {r['hit@5']:.1%} | {r['mrr']:.3f} | "
                     f"{', '.join(r['misses_at_1']) or '-'} |")
    return "\n".join(lines) + "\n"


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--docs", default="docs")
    p.add_argument("--out", default="results")
    args = p.parse_args()

    index = Index.from_dir(args.docs)
    report = ["# Hybrid vs vector vs BM25\n", f"{len(index.chunks)} chunks. Same chunks and embeddings for every method.\n"]
    all_results = {}
    for name, path in (("Paraphrased questions", "eval/paraphrase.jsonl"), ("Keyword / identifier queries", "eval/keyword.jsonl")):
        cases = load(path)
        res = evaluate(index, cases)
        all_results[name] = res
        report.append(table(name, res, len(cases)))
        print(table(name, res, len(cases)))
    Path(args.out).mkdir(exist_ok=True)
    Path(args.out, "comparison.md").write_text("\n".join(report))
    Path(args.out, "comparison.json").write_text(json.dumps(all_results, indent=2))


if __name__ == "__main__":
    main()
