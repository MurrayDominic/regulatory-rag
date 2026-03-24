# Session Notes

## Session: 2026-03-24

### What was done
- Ran /office-hours to design the project — produced an approved design doc
- Created the full project scaffold at C:\Users\Dominic\Documents\Code\regulatory-rag\
- Set up git repo, connected to GitHub (github.com/MurrayDominic/regulatory-rag)
- Created Python virtual environment (Python 3.9)
- Ran /plan-eng-review — caught and fixed dependency issues before any code was written

### What was changed
- `requirements.txt` — fixed 4 missing LlamaIndex modular packages, fixed wrong reranker package, pinned ragas==0.1.21
- `tests/` — 7 per-module test stub files created (test_loader, test_chunker, test_embedder, test_hybrid, test_hyde, test_reranker, test_run_evals)
- `tests/test_pipeline.py` — scaffold tests (5 passing)
- `src/evaluation/test_set.json` — 50-question test set, Q001-Q010 marked human-annotated
- `data/corpus_manifest.json` — 15 MAS source documents listed with URLs
- All stub files: loader.py, chunker.py, embedder.py, hybrid.py, hyde.py, reranker.py, pipeline.py, prompts.py, run_evals.py, visualise.py, ui.py, download_corpus.py

### What is broken or incomplete
- Nothing is broken — all 5 scaffold tests pass
- All source files are stubs (docstrings + TODOs only — no logic implemented yet)
- 10 human-annotated questions (Q001-Q010) have placeholder ground_truth — to be filled in during Weekend 3 after reading source docs

### Next steps (in order)
1. **Activate the venv**: `venv\Scripts\activate` (run this every session)
2. **Install dependencies**: `pip install -r requirements.txt` (first time only — will take a few minutes)
3. **Download MAS PDFs manually** — go to mas.gov.sg and download the 15 documents listed in data/corpus_manifest.json, save to data/raw/
4. **Implement loader.py** — PyMuPDF loading + metadata extraction per the docstring spec
5. **Implement chunker.py** — SentenceSplitter (512/64) + heading boundary detection
6. **Implement embedder.py** — embed chunks, populate ChromaDB; BM25 rebuilt in memory on startup (not persisted)
7. **Write tests alongside each module** — fill in the test stub files as you go
8. **Run pytest** after each module to confirm tests pass

### Key architecture decisions (don't relitigate these)
- RAGAS pinned to 0.1.21 — do not upgrade, the API changed incompatibly in 0.2+
- BM25 rebuilt once on startup, shared across all 4 pipeline configurations — not per-query
- Local cross-encoder (cross-encoder/ms-marco-MiniLM-L-6-v2) — no Cohere API needed
- 4 configurations for ablation: baseline, hybrid_only, hybrid_reranked, full_pipeline
- Each configuration runs retrieval FRESH — no caching between configs in eval run
- HyDE uses Claude Haiku (cheap, fast) — not Sonnet
- Python 3.9 accepted (EOL risk noted but accepted)
- Explicit if/elif config switching in pipeline.py — not factory pattern

### Open questions
- None — all design decisions are locked in the approved design doc at:
  ~/.gstack/projects/regulatory-rag/Dominic-master-design-20260324-220521.md

### Outside voice findings to keep in mind
- HyDE+BM25 fusion is intentional: BM25 on original query, dense on HyDE query, fused via RRF
- Ablation chart (the README hero image) must specify which corpus it was run on (15-doc MAS only, not the expanded 40-80 doc corpus)
- When you add FCA/IAIS docs later, re-run the ablation on the expanded corpus separately — don't compare scores across different corpus sizes
