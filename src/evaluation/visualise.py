"""
visualise.py — Ablation chart and radar chart generation.

Produces two charts from eval_results/summary.csv:

Chart 1 — Grouped Bar Chart (README hero image):
    X-axis: pipeline configurations (baseline, hybrid_only, hybrid_reranked, full_pipeline)
    Y-axis: score (0–1)
    Groups: faithfulness, answer_relevancy, context_precision
    Saved to: eval_results/ablation_chart.png

Chart 2 — Radar Chart (per difficulty level):
    Axes: faithfulness, answer_relevancy, context_precision
    Series: factual / comparative / synthesis question subsets
    Saved to: eval_results/radar_chart.png

Both charts should clearly label which configuration performs best and worst.
If a configuration performs WORSE than baseline on a metric, label it explicitly —
this is a valid and interesting finding, not an error.
"""

import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

RESULTS_DIR = Path("eval_results")

# TODO: implement plot_ablation_bar_chart(summary_df: pd.DataFrame) -> None
# TODO: implement plot_radar_chart(results_by_difficulty: dict) -> None
