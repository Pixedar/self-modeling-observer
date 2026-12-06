"""Draw the paired prediction and selection contrasts from the checked-in evidence.

Run from any directory with Python 3 and Matplotlib installed.
"""
from pathlib import Path
import json
import statistics

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

HERE = Path(__file__).resolve().parent
EVIDENCE = HERE.parent / "evidence"
SEEDS = range(10, 16)


def load(name):
    return json.loads((EVIDENCE / name).read_bytes())["rows"]


def draw(compact=False):
    forecast = {row["seed"]: row for row in load("schema_baseline_analysis.json")}
    persistence = {(row["seed"], row["arm"]): row["persistence"]
                   for row in load("mean_analysis.json")}

    # The forecast comparison uses the six reference starts, excluding the
    # separately selected fresh case. Both panels therefore use the same starts.
    forecast_pairs = [(forecast[s]["mean_centered_r2"], forecast[s]["schema_centered_r2"])
                      for s in SEEDS]
    selection_pairs = [(persistence[s, "mean_own"], persistence[s, "context_own"])
                       for s in SEEDS]

    ink, gray, teal, amber = "#162d37", "#a4afb1", "#006e70", "#a45119"
    fig, axes = plt.subplots(2, 1, figsize=(4.1, 6.85) if compact else (7.1, 7.85))
    fig.patch.set_facecolor("white")
    fig.subplots_adjust(left=.205 if compact else .18, right=.97, top=.765 if compact else .795, bottom=.10, hspace=.74)
    fig.text(.04,.965,"What does the better forecast buy?",color=ink,weight="bold",fontsize=13.0 if compact else 20)
    fig.text(.04,.925,"Six starts, two ways of guiding selection" if compact else "Same six starts, two ways to guide the next reading",color=ink,fontsize=10 if compact else 13.3)
    legend = [Line2D([],[],marker="D",markersize=7,linestyle="",color=amber,markerfacecolor="white",markeredgewidth=1.7,label="Own recent average"),
              Line2D([],[],marker="o",markersize=8,linestyle="",color=teal,label="Own context forecast")]
    fig.legend(handles=legend,loc="upper left",bbox_to_anchor=(.015,.91),frameon=False,ncol=1 if compact else 2,
               fontsize=9.6 if compact else 11,handletextpad=.2,columnspacing=1.5)
    panels = [
        (forecast_pairs, "Predicting what attention selects", "Forecast accuracy   ·   centered R²", (-.014,.375), [0,.1,.2,.3]),
        (selection_pairs, "Keeping a distinctive way of selecting", "Persistence   ·   difference in correlations", (-.02,.49), [0,.1,.2,.3,.4]),
    ]
    for ax,(pairs,title,label,limits,ticks) in zip(axes,panels):
        ax.set_title(title if not compact else ("Predicting attention" if ax is axes[0] else "Keeping selection distinctive"),loc="left",fontweight="bold",fontsize=12 if compact else 14,color=ink,pad=7)
        ax.set_xlim(limits); ax.set_ylim(5.55,-.55)
        ax.set_xticks(ticks); ax.set_yticks(range(6), [f"Start {s}" for s in SEEDS])
        ax.tick_params(axis="both", labelsize=10.4,length=0, pad=5,colors=ink)
        for side in ax.spines.values(): side.set_visible(False)
        ax.set_axisbelow(True); ax.grid(axis="x",color="#ddddda",linewidth=.75)
        ax.set_xlabel(label if not compact else ("Forecast accuracy · centered R²" if ax is axes[0] else "Persistence · correlation difference"),fontsize=9.5 if compact else 11.2,labelpad=7,color=ink)
        for i,(average,context) in enumerate(pairs):
            ax.plot([average,context],[i,i],color=gray,lw=2.2,zorder=2)
            ax.scatter([context],[i],s=61,marker="o",facecolor=teal,linewidth=.7,edgecolor="white",zorder=3)
            ax.scatter([average],[i],s=43,marker="D",facecolors="none",edgecolor=amber,linewidth=1.65,zorder=4)
    filename="forecast-and-selection-phone.png" if compact else "forecast-and-selection.png"
    fig.savefig(HERE / filename,dpi=155,facecolor="white",
                metadata={"Title":"Predicting attention and maintaining distinctive selection"})
    plt.close(fig)
    if compact:
        return
    for pairs,_,_,_,_ in panels:
        print("Mean with recent average / context forecast:",
              *(round(statistics.mean(v),3) for v in zip(*pairs)))


if __name__ == "__main__":
    draw()
    draw(compact=True)

