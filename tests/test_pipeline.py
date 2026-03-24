"""
test_pipeline.py — Unit tests for pipeline components.

Run with: pytest tests/

Tests to implement:
    - test_chunker_respects_chunk_size
    - test_chunker_preserves_metadata
    - test_heading_detection
    - test_metadata_schema_completeness
    - test_citation_format
    - test_pipeline_configurations_are_independent (no shared retrieval state)
    - test_human_annotated_subset_has_ground_truth
"""

import json
from pathlib import Path


def test_test_set_has_correct_count():
    """50 questions in test set."""
    test_set = json.loads(Path("src/evaluation/test_set.json").read_text())
    assert len(test_set) == 50


def test_human_annotated_questions_exist():
    """At least 10 questions with annotation='human'."""
    test_set = json.loads(Path("src/evaluation/test_set.json").read_text())
    human_questions = [q for q in test_set if q.get("annotation") == "human"]
    assert len(human_questions) >= 10


def test_human_annotated_questions_have_ground_truth():
    """Human-annotated questions must have a ground_truth field."""
    test_set = json.loads(Path("src/evaluation/test_set.json").read_text())
    human_questions = [q for q in test_set if q.get("annotation") == "human"]
    for q in human_questions:
        assert "ground_truth" in q, f"Question {q['id']} missing ground_truth"
        assert q["ground_truth"] != "", f"Question {q['id']} has empty ground_truth"


def test_corpus_manifest_schema():
    """All manifest entries have required fields."""
    manifest = json.loads(Path("data/corpus_manifest.json").read_text())
    required_fields = {"doc_id", "doc_title", "regulator", "year", "url", "filename"}
    for entry in manifest:
        missing = required_fields - set(entry.keys())
        assert not missing, f"Entry {entry.get('doc_id')} missing fields: {missing}"


def test_difficulty_distribution():
    """Test set covers all three difficulty levels."""
    test_set = json.loads(Path("src/evaluation/test_set.json").read_text())
    difficulties = {q["difficulty"] for q in test_set}
    assert "factual" in difficulties
    assert "comparative" in difficulties
    assert "synthesis" in difficulties
