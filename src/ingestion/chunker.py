"""
chunker.py — Semantic chunking of loaded document pages.

Uses LlamaIndex SentenceSplitter:
    chunk_size=512, chunk_overlap=64

Section-aware: never splits across a detected heading boundary.
Heading detection uses PyMuPDF font-size heuristic (see loader.py).

Output: LlamaIndex Document nodes ready for embedding.
"""

from llama_index.core.node_parser import SentenceSplitter

CHUNK_SIZE = 512
CHUNK_OVERLAP = 64

# TODO: implement chunk_documents(documents: list[dict]) -> list[Node]
# TODO: implement detect_heading(block, avg_body_font_size: float) -> bool
