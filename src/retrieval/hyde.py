"""
hyde.py — HyDE (Hypothetical Document Embeddings) query rewriting.

Strategy:
    1. Use Claude Haiku to generate a short hypothetical answer to the query.
       (~$0.003 per call — negligible cost at 50-question eval scale)
    2. Embed the hypothetical answer instead of (or alongside) the raw query.
    3. Use include_original=True to retrieve on both raw query + hypothetical answer,
       then merge results — safer than HyDE alone on fact-bound regulatory text.

IMPORTANT — ablation note:
    HyDE may hurt retrieval precision on regulatory text because:
    - Regulatory queries are exact-match oriented (specific codes, section refs)
    - HyDE drifts toward generic regulatory language, not corpus-specific phrasing
    - BM25 already handles exact-match cases well

    The evaluation will quantify this. If HyDE hurts, that's a valid finding.
    Do not "fix" the pipeline to hide a negative HyDE result.

Model: claude-haiku-4-5 (low cost, fast — appropriate for hypothetical generation)
"""

import os
from dotenv import load_dotenv

load_dotenv()

HYDE_MODEL = "claude-haiku-4-5-20251001"

# TODO: implement generate_hypothetical_answer(query: str) -> str
# TODO: integrate with LlamaIndex HyDEQueryTransform
