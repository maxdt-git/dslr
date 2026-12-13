import sys

from dslr.io import load_csv, numeric_features
from dslr.stats import describe

STATS = ("Count", "Mean", "Std", "Min", "Max", "25%", "50%", "75%", "Max")


def main() -> None:
    if len(sys.argv) != 2:
        sys.exit(f"Usage: {sys.argv[0]} <dataset.csv>")

    df = load_csv(sys.argv[1])
    features = numeric_features(df)
    if not features:
        sys.exit("Error: no numeric feature found")

    summary: dict[str, dict[str, float]] = {}
    for feature in features:
        values = df[feature].tolist()
        summary[feature] = describe(values)

    widths: dict[str, int] = {}
    for feature in features:
        width = len(feature)
        if width < 14:
            width = 14
        widths[feature] = width + 2

    header = " " * 6
    for feature in features:
        header += feature.rjust(widths[feature])
    print(header)

    for stat in STATS:
        line = stat.ljust(6)
        for feature in features:
            value = summary[feature][stat]
            text = f"{value:.6f}"
            line += text.rjust(widths[feature])
        print(line)


if __name__ == "__main__":
    main()
