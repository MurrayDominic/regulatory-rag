# Regulatory Intelligence RAG — MAS / FCA / IAIS

A production-quality RAG pipeline for querying financial regulatory documents in natural language.
Implements query rewriting (HyDE), hybrid retrieval (BM25 + dense vector), cross-encoder reranking,
and a quantitative RAGAS evaluation harness with ablation study.

---

## Why this is not a tutorial project

Most RAG demos do: chunk PDF → embed → retrieve → answer.

This system adds:

| Component | What it does | Why it matters |
|-----------|-------------|----------------|
| **Hybrid retrieval** (BM25 + dense) | BM25 catches exact regulation codes ("PS22/9", "ICP 16") that semantic search misses | Neither retriever alone is sufficient for regulatory text |
| **Cross-encoder reranking** | Re-scores top-6 candidates with a full cross-encoder model | Improves precision on ambiguous queries; adds ~200ms latency |
| **HyDE query rewriting** | Generates a hypothetical answer before retrieval to improve semantic alignment | Ablated to measure actual contribution on this corpus |
| **RAGAS evaluation harness** | 50-question test set across 3 difficulty levels with partial human annotation | Breaks the circularity of LLM-judged evaluation |

---

## Results

<!-- INSERT ABLATION CHART HERE after Weekend 2 Day 2 eval run -->

| Configuration | Faithfulness | Answer Relevancy | Context Precision |
|--------------|-------------|-----------------|------------------|
| Baseline (dense only) | — | — | — |
| Hybrid only | — | — | — |
| Hybrid + reranking | — | — | — |
| Full pipeline (+ HyDE) | — | — | — |

*Human-annotated subset (n=10): context_recall — [INSERT AFTER EVAL]*

---

## Quick start

```bash
git clone https://github.com/MurrayDominic/regulatory-rag
cd regulatory-rag
pip install -r requirements.txt
cp .env.example .env   # add your API keys (ANTHROPIC_API_KEY + OPENAI_API_KEY)

python scripts/download_corpus.py   # download regulatory PDFs
python src/ingestion/loader.py      # process + chunk corpus
python src/ingestion/embedder.py    # build ChromaDB + BM25 index

streamlit run app/ui.py             # launch demo UI
```

To run the ablation evaluation:
```bash
python src/evaluation/run_evals.py  # runs RAGAS over 4 configurations × 50 questions (~$3–6)
python src/evaluation/visualise.py  # generates ablation bar chart + radar chart
```

---

## Architecture

```
PDF corpus (MAS / FCA / IAIS)
    ↓
PyMuPDF loader + heading detection
    ↓
SentenceSplitter (chunk_size=512, overlap=64)
    ↓ ─────────────────────────────────────────
    ├── ChromaDB (dense vector store)
    └── BM25 index (persisted to data/bm25_index/)
                                                ↓
Query ──→ [HyDE rewriting (Haiku)] ──→ Hybrid retriever (RRF)
                                                ↓
                            Cross-encoder reranking (ms-marco-MiniLM)
                                                ↓
                            Claude Sonnet generation + inline citations
                                                ↓
                            Answer: [DocTitle, Section X, p.N]
```

---

## Evaluation methodology

- **50 questions** across 3 difficulty levels: factual (20), comparative (20), synthesis (10)
- **4 configurations** compared: baseline → hybrid → hybrid+reranked → full pipeline
- **RAGAS metrics** (Claude-judged, all 50): faithfulness, answer relevancy, context precision
- **Human-annotated subset** (n=10): context recall measured against ground-truth answers
  written by the author after reading source documents — breaks evaluator circularity

```bash
python src/evaluation/run_evals.py
```

---

## Tech stack

Python · LlamaIndex · ChromaDB · OpenAI text-embedding-3-small · Claude API ·
sentence-transformers (cross-encoder/ms-marco-MiniLM-L-6-v2) · RAGAS · Streamlit

**No paid retrieval API dependencies.** Cross-encoder runs locally (~400MB download, ~200ms/query on CPU).

---

## Corpus

15 MAS documents (Weekend 1) + FCA + IAIS documents (Weekend 3).
All source documents are publicly available — see `data/corpus_manifest.json` for the full list with URLs.

---

## CV / LinkedIn framing

> Regulatory Intelligence RAG System — Built a production-quality RAG pipeline over MAS/FCA/IAIS
> regulatory documents implementing HyDE query rewriting, hybrid BM25+dense retrieval, and a RAGAS
> evaluation harness with ablation study across 4 pipeline configurations. Technologies: Python,
> LlamaIndex, ChromaDB, Claude API, sentence-transformers.
