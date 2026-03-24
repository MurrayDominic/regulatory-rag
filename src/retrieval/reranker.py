"""
reranker.py — Cross-encoder reranking of retrieved candidates.

Model: cross-encoder/ms-marco-MiniLM-L-6-v2 (HuggingFace, free, local)
    - Downloads ~400MB on first use (cached in HuggingFace model cache)
    - CPU inference: ~100–300ms per reranking call on standard laptop
    - top_n=4: re-scores top-6 candidates, returns top 4

Why local cross-encoder over Cohere Rerank:
    - No paid API dependency — fully reproducible by anyone who clones the repo
    - Demonstrates ML depth: shows understanding of what a cross-encoder is,
      not just how to call a managed reranking API
    - Sufficient quality for this corpus size

LlamaIndex integration:
    from llama_index.postprocessor import SentenceTransformerRerank
    reranker = SentenceTransformerRerank(
        model='cross-encoder/ms-marco-MiniLM-L-6-v2',
        top_n=4
    )
"""

from llama_index.postprocessor import SentenceTransformerRerank

RERANKER_MODEL = "cross-encoder/ms-marco-MiniLM-L-6-v2"
TOP_N = 4

# TODO: implement build_reranker() -> SentenceTransformerRerank
# TODO: implement rerank(nodes: list[NodeWithScore], query: str) -> list[NodeWithScore]
