"""
embedder.py — Embedding and vector store population.

Embedding model: OpenAI text-embedding-3-small (1536-dim)
    Cost: ~$0.02 per 1M tokens (~$0.005 for full 15-doc corpus)

Vector store: ChromaDB (local, persisted to data/chroma_db/)
BM25 index:   persisted to data/bm25_index/ (built alongside ChromaDB)

Both stores are rebuilt from scratch when this module is run.
Do NOT cache retrievals between ablation configurations — each
configuration must re-query its own retriever to produce valid
comparison results.
"""

import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

CHROMA_PATH = Path("data/chroma_db")
BM25_PATH = Path("data/bm25_index")

# TODO: implement build_index(nodes: list[Node]) -> tuple[VectorStoreIndex, BM25Retriever]
# TODO: implement load_index() -> tuple[VectorStoreIndex, BM25Retriever]
