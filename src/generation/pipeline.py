"""
pipeline.py — End-to-end RAG query pipeline.

Supports 4 configurations for ablation study:
    "baseline"        — dense-only retrieval, no HyDE, no reranking
    "hybrid_only"     — BM25 + dense fusion, no HyDE, no reranking
    "hybrid_reranked" — BM25 + dense fusion + cross-encoder reranking, no HyDE
    "full_pipeline"   — all components: hybrid + reranking + HyDE

IMPORTANT: each configuration re-runs retrieval from scratch.
Do NOT share retrieved nodes between configurations — the ablation
requires each config to independently retrieve its own candidates.

Generation model: claude-sonnet-4-6 (or configurable via env)
"""

import os
from dotenv import load_dotenv

load_dotenv()

GENERATION_MODEL = os.getenv("GENERATION_MODEL", "claude-sonnet-4-6")

CONFIGURATIONS = ["baseline", "hybrid_only", "hybrid_reranked", "full_pipeline"]


# TODO: implement query(
#     question: str,
#     config: str,
#     index,
#     bm25_retriever,
#     reranker,
# ) -> dict  # {"answer": str, "sources": list[dict], "config": str}
