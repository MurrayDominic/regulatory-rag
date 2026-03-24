"""
download_corpus.py — Automated corpus download.

Reads data/corpus_manifest.json and downloads each PDF to data/raw/.
Skips files that already exist.

Usage:
    python scripts/download_corpus.py

Note: Some MAS/FCA/IAIS documents may require manual download if the URL
redirects to a landing page rather than a direct PDF link. The script will
warn for any failed downloads and print the URL for manual retrieval.
"""

import json
import requests
from pathlib import Path

MANIFEST_PATH = Path("data/corpus_manifest.json")
RAW_DIR = Path("data/raw")

# TODO: implement download_document(entry: dict) -> bool
# TODO: implement download_all() -> None

if __name__ == "__main__":
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    with open(MANIFEST_PATH) as f:
        manifest = json.load(f)
    print(f"Corpus manifest loaded: {len(manifest)} documents")
    print("TODO: implement download logic")
