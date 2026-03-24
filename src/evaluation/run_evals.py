"""
run_evals.py — RAGAS evaluation runner across all 4 pipeline configurations.

Runs each configuration over the 50-question test set and records metrics.

Configurations (in order):
    "baseline"        — dense-only, no HyDE, no reranking
    "hybrid_only"     — BM25 + dense, no HyDE, no reranking
    "hybrid_reranked" — BM25 + dense + cross-encoder, no HyDE
    "full_pipeline"   — all components including HyDE

RAGAS metrics per configuration (all 50 questions):
    - faithfulness         (Claude-judged: are claims supported by context?)
    - answer_relevancy     (Claude-judged: is the answer responsive to the question?)
    - context_precision    (Claude-judged: are retrieved chunks relevant?)

Additional metric on human-annotated subset only (Q001–Q005, annotation="human"):
    - context_recall       (requires ground truth: does context contain needed info?)

Results saved to:
    eval_results/results_{config}_{timestamp}.csv
    eval_results/summary.csv  (all configs side by side)

IMPORTANT — do not share retrieved nodes between configurations.
Each config must independently retrieve its own candidates.
"""

import json
import os
from pathlib import Path
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()

CONFIGURATIONS = ["baseline", "hybrid_only", "hybrid_reranked", "full_pipeline"]
RESULTS_DIR = Path("eval_results")
TEST_SET_PATH = Path("src/evaluation/test_set.json")

# TODO: implement run_configuration(config: str, test_cases: list[dict]) -> pd.DataFrame
# TODO: implement run_all_configurations() -> dict[str, pd.DataFrame]
# TODO: implement save_results(results: dict) -> None
