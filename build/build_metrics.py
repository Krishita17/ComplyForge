# -*- coding: utf-8 -*-
"""Generate figures/08_security_metrics.png — security KPI trends (Clause 9.1).

    python build/build_metrics.py

Synthetic monthly measurements for 2026 showing the ISMS maturing toward its objectives.
"""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

FIG = os.path.join(os.path.dirname(__file__), "..", "figures", "08_security_metrics.png")

MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov"]
# Synthetic monthly series (%), trending toward targets
SERIES = {
    "Weighted ISMS compliance": ([52, 55, 58, 61, 64, 67, 70, 72, 74, 77, 79], "#1f5c8b"),
    "Awareness training completion": ([80, 82, 85, 88, 90, 91, 92, 93, 94, 95, 96], "#2e8b7a"),
    "Critical-vuln SLA adherence": ([40, 42, 45, 48, 52, 55, 58, 60, 62, 64, 65], "#c0392b"),
    "MFA coverage (workforce)": ([90, 92, 94, 96, 98, 99, 100, 100, 100, 100, 100], "#8e44ad"),
}
INK = "#1F2933"; GRID = "#D8DEE6"

plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11,
                     "text.color": INK, "axes.labelcolor": INK,
                     "xtick.color": INK, "ytick.color": INK,
                     "axes.titleweight": "bold", "figure.dpi": 140})


def main():
    fig, ax = plt.subplots(figsize=(9.6, 5.2))
    for label, (vals, color) in SERIES.items():
        ax.plot(MONTHS, vals, marker="o", markersize=4, lw=2.2, color=color, label=label)
        ax.annotate(f"{vals[-1]}%", (len(MONTHS) - 1, vals[-1]),
                    textcoords="offset points", xytext=(8, 0), va="center",
                    fontsize=9, fontweight="bold", color=color)
    ax.axhline(95, color="#8a93a0", ls="--", lw=1.1)
    ax.text(0, 96, "target 95%", color="#5A626C", fontsize=8.5)
    ax.set_ylim(35, 105)
    ax.set_ylabel("percent")
    ax.set_title("Security objective trends — 2026 (ISO 27001 Clause 9.1 measurement)")
    ax.yaxis.grid(True, color=GRID); ax.set_axisbelow(True)
    for sp in ("top", "right"):
        ax.spines[sp].set_visible(False)
    ax.legend(loc="lower center", bbox_to_anchor=(0.5, -0.26), ncol=2, frameon=False,
              fontsize=9)
    fig.text(0.01, 0.005, "ComplyForge · Sightline · synthetic monthly measurements",
             fontsize=7, color="#7A828C")
    fig.subplots_adjust(bottom=0.24)
    fig.savefig(FIG, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print("wrote", os.path.relpath(FIG))


if __name__ == "__main__":
    main()
