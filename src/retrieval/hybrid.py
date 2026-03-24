"""
hybrid.py — Hybrid retrieval: BM25 + dense vector search merged via RRF.

Why hybrid for regulatory text:
    - Dense (semantic) search: captures meaning and paraphrases
    - BM25 (keyword) search: catches exact regulation codes ("PS22/9", "ICP 16",
      "Section 4.2") that semantic search often misses
    - Neither alone is sufficient; Reciprocal Rank Fusion (RRF) merges ranked lists

Configuration:
    dense_retriever:  similarity_top_k=10
    bm25_retriever:   similarity_top_k=10
    fusion output:    similarity_top_k=6 (passed to reranker)
    mode:             'reciprocal_rerank' (RRF)

BM25 index persistence:
    Built once during ingestion, persisted to data/bm25_index/
    Loaded from disk on subsequent runs — do not rebuild on every query.
"""

from llama_index.retrievers.bm25 import BM25Retriever
from llama_index.core.retrievers import QueryFusionRetriever

# TODO: implement build_hybrid_retriever(index, bm25_retriever) -> QueryFusionRetriever
# TODO: implement retrieve(query: str, retriever: QueryFusionRetriever) -> list[NodeWithScore]
