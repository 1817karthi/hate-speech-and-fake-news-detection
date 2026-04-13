from __future__ import annotations

from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt


def make_bar_chart(out_dir: Path) -> Path:
    criteria = [
        "Detection Robustness",
        "Interpretability Support",
        "Operational Stability",
        "End-to-End Automation",
    ]
    existing = [45, 35, 50, 40]
    proposed = [88, 82, 90, 92]

    x = np.arange(len(criteria))
    width = 0.35

    fig, ax = plt.subplots(figsize=(10, 5))
    ax.bar(x - width / 2, existing, width, label="Existing System", color="#ff8a80")
    ax.bar(x + width / 2, proposed, width, label="Proposed System", color="#80d8ff")

    ax.set_title("Comparative Analysis: Existing vs Proposed System", fontsize=12, weight="bold")
    ax.set_ylabel("Score (%)")
    ax.set_ylim(0, 100)
    ax.set_xticks(x)
    ax.set_xticklabels(criteria, rotation=15, ha="right")
    ax.legend()
    ax.grid(axis="y", linestyle="--", alpha=0.4)
    fig.tight_layout()

    out_file = out_dir / "comparison_bar_chart.png"
    fig.savefig(out_file, dpi=200)
    plt.close(fig)
    return out_file


def make_radar_chart(out_dir: Path) -> Path:
    labels = [
        "Context Understanding",
        "Multi-task Capability",
        "Graph Reasoning",
        "Reliability",
        "Explainability",
        "Deployment Readiness",
        "Scalability",
        "Maintainability",
    ]
    existing = [4, 3, 2, 4, 3, 5, 4, 5]
    proposed = [9, 9, 9, 9, 8, 9, 8, 9]

    angles = np.linspace(0, 2 * np.pi, len(labels), endpoint=False).tolist()
    angles += angles[:1]

    existing_vals = existing + existing[:1]
    proposed_vals = proposed + proposed[:1]

    fig, ax = plt.subplots(figsize=(7, 7), subplot_kw=dict(polar=True))
    ax.plot(angles, existing_vals, linewidth=2, label="Existing System", color="#d32f2f")
    ax.fill(angles, existing_vals, alpha=0.15, color="#d32f2f")
    ax.plot(angles, proposed_vals, linewidth=2, label="Proposed System", color="#0288d1")
    ax.fill(angles, proposed_vals, alpha=0.15, color="#0288d1")

    ax.set_xticks(angles[:-1])
    ax.set_xticklabels(labels, fontsize=8)
    ax.set_yticks([2, 4, 6, 8, 10])
    ax.set_yticklabels(["2", "4", "6", "8", "10"])
    ax.set_ylim(0, 10)
    ax.set_title("Radar Comparison (0-10 Scale)", y=1.08, fontsize=12, weight="bold")
    ax.legend(loc="upper right", bbox_to_anchor=(1.3, 1.1))
    fig.tight_layout()

    out_file = out_dir / "comparison_radar_chart.png"
    fig.savefig(out_file, dpi=220, bbox_inches="tight")
    plt.close(fig)
    return out_file


def main() -> None:
    repo_root = Path(__file__).resolve().parents[1]
    out_dir = repo_root / "docs" / "charts"
    out_dir.mkdir(parents=True, exist_ok=True)

    bar_file = make_bar_chart(out_dir)
    radar_file = make_radar_chart(out_dir)

    print(f"Saved bar chart: {bar_file}")
    print(f"Saved radar chart: {radar_file}")


if __name__ == "__main__":
    main()

