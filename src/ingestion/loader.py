"""
loader.py — PDF loading and metadata extraction.

Loads PDFs from data/raw/ using PyMuPDF (fitz).
Extracts per-page text with metadata from corpus_manifest.json.

Chunk metadata schema per document:
    {
        "doc_id":      str   — e.g. "MAS_TRM_2021"
        "doc_title":   str   — e.g. "MAS Technology Risk Management Guidelines"
        "regulator":   str   — "MAS" | "FCA" | "IAIS"
        "year":        int   — e.g. 2021
        "section":     str   — best-effort heading (font-size heuristic)
        "page_number": int   — 0-based (display as page_number + 1)
        "chunk_index": int   — position within document
        "text":        str   — chunk text content
    }

Citation format produced downstream:
    [{doc_title}, {section}, p.{page_number + 1}]

Heading detection:
    A text block is treated as a section heading if its average font size
    exceeds (document body average font size × 1.2).
    Image blocks (block_type == 1) are skipped — never chunked across.
"""

import json
from pathlib import Path

# TODO: implement load_document(doc_id: str) -> list[dict]
# TODO: implement load_all_documents() -> list[dict]
# TODO: implement extract_metadata(page, manifest_entry: dict) -> dict
