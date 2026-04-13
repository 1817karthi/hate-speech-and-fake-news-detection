"""
Generate a project data-flow diagram as a PDF (matplotlib).
Usage: python scripts/generate_dfd_pdf.py [--output path/to/file.pdf]
"""

from __future__ import annotations

import argparse
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch


def _box(ax, xy, w, h, text, fc="#e8f4fc", ec="#1565a0", fontsize=8):
    x, y = xy
    patch = FancyBboxPatch(
        (x, y),
        w,
        h,
        boxstyle="round,pad=0.02,rounding_size=0.02",
        facecolor=fc,
        edgecolor=ec,
        linewidth=1.2,
    )
    ax.add_patch(patch)
    ax.text(
        x + w / 2,
        y + h / 2,
        text,
        ha="center",
        va="center",
        fontsize=fontsize,
        wrap=True,
    )
    return patch


def _store(ax, xy, w, h, text, fontsize=8):
    """DFD-style data store (open on right)."""
    x, y = xy
    ax.plot([x, x], [y, y + h], color="#333", linewidth=1.5)
    ax.plot([x + w, x + w], [y, y + h], color="#333", linewidth=1.5)
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=fontsize)


def _arrow(ax, p1, p2, text=None, fontsize=7):
    arr = FancyArrowPatch(
        p1,
        p2,
        arrowstyle="-|>",
        mutation_scale=12,
        linewidth=1,
        color="#333",
        connectionstyle="arc3,rad=0",
    )
    ax.add_patch(arr)
    if text:
        mx, my = (p1[0] + p2[0]) / 2, (p1[1] + p2[1]) / 2
        ax.text(mx, my + 0.02, text, ha="center", fontsize=fontsize, color="#555")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--output",
        default="docs/Data-Flow-Diagram.pdf",
        help="Output PDF path (relative to repo root unless absolute).",
    )
    args = parser.parse_args()

    repo_root = Path(__file__).resolve().parents[1]
    out_path = Path(args.output)
    if not out_path.is_absolute():
        out_path = repo_root / out_path
    out_path.parent.mkdir(parents=True, exist_ok=True)

    fig, ax = plt.subplots(figsize=(11, 8.5))
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")
    fig.patch.set_facecolor("white")

    ax.set_title(
        "Data Flow Diagram — Graph-Augmented Hate Speech & Fake News Detection",
        fontsize=12,
        fontweight="bold",
        pad=12,
    )

    # --- Row 1: User / runtime ---
    _box(ax, (0.05, 0.88), 0.12, 0.06, "User", fc="#fff3e0", ec="#e65100")
    _box(ax, (0.22, 0.86), 0.16, 0.10, "React UI\n(Vite)", fc="#e3f2fd", ec="#1565c0")
    _box(ax, (0.42, 0.86), 0.18, 0.10, "FastAPI\n/health, /predict", fc="#e8f5e9", ec="#2e7d32")
    _store(ax, (0.64, 0.86), 0.14, 0.10, "Model +\ngraph.pt +\ncheckpoints", fontsize=7)
    _arrow(ax, (0.17, 0.91), (0.22, 0.91), "text")
    _arrow(ax, (0.38, 0.91), (0.42, 0.91), "JSON")
    _arrow(ax, (0.60, 0.91), (0.64, 0.91), "load")
    _arrow(ax, (0.71, 0.86), (0.38, 0.86), "scores", fontsize=6)

    # --- Training / data pipeline (left column) ---
    _box(ax, (0.05, 0.72), 0.14, 0.08, "Raw CSV\ndatasets", fc="#fce4ec", ec="#c2185b")
    _box(ax, (0.05, 0.58), 0.14, 0.08, "configs\n(datasets.yaml)", fc="#f3e5f5", ec="#7b1fa2")
    _arrow(ax, (0.12, 0.72), (0.12, 0.66), "")
    _box(ax, (0.24, 0.62), 0.18, 0.12, "prepare_datasets.py\nunify, clean,\ndeduplicate", fc="#e0f2f1", ec="#00695c")
    _arrow(ax, (0.19, 0.68), (0.24, 0.68), "paths")
    _store(ax, (0.46, 0.64), 0.20, 0.10, "unified_dataset.parquet", fontsize=7)
    _arrow(ax, (0.42, 0.69), (0.46, 0.69), "")

    _box(ax, (0.24, 0.44), 0.18, 0.10, "make_splits.py\nstratified IDs", fc="#e0f2f1", ec="#00695c")
    _arrow(ax, (0.56, 0.64), (0.33, 0.54), "dataframe")
    _store(ax, (0.46, 0.42), 0.20, 0.10, "data/splits/\n*.jsonl", fontsize=7)
    _arrow(ax, (0.33, 0.49), (0.46, 0.47), "")

    _box(ax, (0.24, 0.26), 0.18, 0.10, "build_graph.py\nencode + edges", fc="#e0f2f1", ec="#00695c")
    _arrow(ax, (0.56, 0.64), (0.33, 0.36), "posts")
    _store(ax, (0.46, 0.24), 0.20, 0.10, "data/graph/\ngraph.pt", fontsize=7)
    _arrow(ax, (0.33, 0.31), (0.46, 0.29), "")

    _box(ax, (0.70, 0.44), 0.22, 0.14, "train_multitask.py\nHeteroGAT +\nmulti-task +\nFocal loss", fc="#fff8e1", ec="#f57f17")
    _arrow(ax, (0.66, 0.47), (0.70, 0.51), "ids")
    _arrow(ax, (0.66, 0.29), (0.70, 0.47), "graph")
    _arrow(ax, (0.56, 0.64), (0.70, 0.58), "rows", fontsize=6)

    _store(ax, (0.70, 0.24), 0.22, 0.10, "models/\ncheckpoint.pt", fontsize=7)
    _arrow(ax, (0.81, 0.44), (0.81, 0.34), "weights")

    _box(ax, (0.70, 0.08), 0.22, 0.10, "export_model.py\n(optional)", fc="#eceff1", ec="#455a64")
    _arrow(ax, (0.81, 0.24), (0.81, 0.18), "")

    # Fallback note
    ax.text(
        0.05,
        0.06,
        "Runtime: if model/graph load fails, FastAPI uses enhanced keyword-pattern fallback for predictions.",
        fontsize=8,
        style="italic",
        color="#444",
    )

    plt.tight_layout()
    fig.savefig(out_path, format="pdf", bbox_inches="tight", dpi=150)
    plt.close()
    print(f"Saved: {out_path}")


if __name__ == "__main__":
    main()
