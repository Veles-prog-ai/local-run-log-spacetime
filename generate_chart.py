#!/usr/bin/env python3
"""
Generates a high-resolution benchmark chart comparing quantum information recovery
fidelity across Phases 3 to 5 (including the 127-qubit IBM Brisbane Digital Twin).
"""

import matplotlib.pyplot as plt

def create_benchmark_chart():
    architectures = [
        "Phase 3 (v1)\n3-Qubit Basic\n(High Noise)",
        "Phase 3 (v2)\n5-Qubit Horizon\n(High Noise)",
        "Phase 4\n7-Qubit GHZ\n(Modern QPU)",
        "Phase 3B\n5-Qubit Horizon\n(Modern QPU)",
        "Phase 4B\n8-Qubit Ancilla\n(Modern QPU)",
        "Phase 5\nIBM Brisbane\n(127Q Twin)"
    ]
    
    fidelities = [88.18, 86.62, 90.14, 91.55, 92.63, 96.68]
    colors = ["#6c757d", "#d9534f", "#5bc0de", "#0275d8", "#20c997", "#28a745"]

    fig, ax = plt.subplots(figsize=(11, 5.5), dpi=300)
    fig.patch.set_facecolor("#0d1117")
    ax.set_facecolor("#0d1117")

    bars = ax.bar(architectures, fidelities, color=colors, width=0.52, edgecolor="#30363d", linewidth=1.2)

    # Reference line for Ideal Vacuum (100%)
    ax.axhline(100.0, color="#f0f6fc", linestyle="--", linewidth=1, alpha=0.6, label="Ideal Vacuum Baseline (100%)")

    # Add percentage labels on top of each bar
    for bar, val in zip(bars, fidelities):
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            val + 0.5,
            f"{val:.2f}%",
            ha="center",
            va="bottom",
            color="#ffffff",
            fontsize=10.5,
            fontweight="bold"
        )

    ax.set_ylim(80, 103.5)
    ax.set_ylabel("Recovered State Fidelity (%)", color="#c9d1d9", fontsize=11, fontweight="bold")
    ax.set_title(
        "Black Hole ER=EPR Information Recovery Across Quantum Architectures (2048 Shots)",
        color="#ffffff",
        fontsize=12.5,
        fontweight="bold",
        pad=16
    )

    ax.tick_params(axis="x", colors="#c9d1d9", labelsize=9)
    ax.tick_params(axis="y", colors="#c9d1d9", labelsize=10)
    ax.grid(axis="y", color="#30363d", linestyle=":", linewidth=0.8, alpha=0.7)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_color("#30363d")
    ax.spines["bottom"].set_color("#30363d")

    legend = ax.legend(loc="lower right", frameon=True, facecolor="#161b22", edgecolor="#30363d")
    for text in legend.get_texts():
        text.set_color("#c9d1d9")

    plt.tight_layout()
    plt.savefig("benchmark_results.png", dpi=300)
    plt.close(fig)
    print("Updated chart successfully saved to: benchmark_results.png")

if __name__ == "__main__":
    create_benchmark_chart()

