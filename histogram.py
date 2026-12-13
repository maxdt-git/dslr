import pandas as pd
import sys
import matplotlib.pyplot as plt
from matplotlib.axes import Axes

from dslr.io import load_csv, numeric_features
from dslr.stats import clean, minimum, maximum

HOUSES = "Gryffindor", "Hufflepuff", "Ravenclaw", "Slytherin"


def plot_course(ax: Axes, df: pd.DataFrame, course: str) -> None:
    all_values = clean(df[course].tolist())
    mini = minimum(all_values)
    maxi = maximum(all_values)
    n_bins = 30
    width = (maxi - mini) / n_bins

    bins: list[float] = []
    for i in range(n_bins + 1):
        bins.append(mini + i * width)

    for house in HOUSES:
        house_df = df[df["Hogwarts House"] == house]
        data = clean(house_df[course].tolist())
        ax.hist(data, bins=bins, alpha=0.5, label=house)

    ax.set_title(course)
    ax.set_xlabel("Score")
    ax.set_ylabel("Participants")


def main() -> None:
    if len(sys.argv) != 2:
        sys.exit(f"Usage: {sys.argv[0]} <dataset.csv>")

    df = load_csv(sys.argv[1])
    if "Hogwarts House" not in df.columns:
        sys.exit("Error: column 'Hogwarts House' not found")
    if df["Hogwarts House"].dropna().empty:
        sys.exit("Error: column 'Hogwarts House' is empty (use the train dataset)")
    fig, axes = plt.subplots(4, 4, figsize=(16,12))
    axes = axes.flatten()
    courses = numeric_features(df)

    for course, ax in zip(courses, axes):
        plot_course(ax, df, course)

    for graph in axes[len(courses):]:
        graph.axis("off")

    handles, labels = axes[0].get_legend_handles_labels()
    fig.legend(handles, labels, loc="lower right")
    fig.tight_layout()
    plt.show()


if __name__ == "__main__":
    main()
