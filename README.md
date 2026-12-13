# DSLR — Datascience × Logistic Regression

Recreate Hogwarts' Sorting Hat: classify students into their house from their course scores with a one-vs-all logistic regression implemented from scratch (42 school project, AI/ML branch).

![Python](https://img.shields.io/badge/python-3.12+-blue) ![Status](https://img.shields.io/badge/status-work%20in%20progress-orange)

> 🚧 **Work in progress** — data analysis and visualization are under way; the classifier is not done yet.

## Goals

1. **Data analysis** — reimplement the statistics behind `pandas.describe()` without using built-in helpers (count, mean, std, min, quartiles, max).
2. **Data visualization** — histogram, scatter plot and pair plot to choose the features that best separate the four houses.
3. **Logistic regression** — train a one-vs-all classifier with gradient descent and predict the house of each student in the test set.

## Progress

| Script | Description | Status |
| --- | --- | --- |
| `describe.py` | Statistics for every numeric feature | ✅ |
| `histogram.py` | Score distribution per house for each course | ✅ |
| `scatter_plot.py` | The two most similar features | ⏳ |
| `pair_plot.py` | Scatter plot matrix of all features | ⏳ |
| `logreg_train.py` | Train the one-vs-all model → `weights.json` | ⏳ |
| `logreg_predict.py` | Predict houses → `houses.csv` | ⏳ |

## Project structure

```
.
├── datasets/           # dataset_train.csv, dataset_test.csv
├── dslr/               # shared package
│   ├── io.py           # CSV loading, numeric feature detection
│   ├── stats.py        # hand-written statistics (mean, std, percentiles…)
│   ├── preprocessing.py
│   ├── model.py
│   └── plot.py
├── describe.py
├── histogram.py
├── scatter_plot.py
├── pair_plot.py
├── logreg_train.py
└── logreg_predict.py
```

## Requirements

- Python 3.12+
- [uv](https://docs.astral.sh/uv/)

## Usage

```bash
uv sync
uv run describe.py datasets/dataset_train.csv
uv run histogram.py datasets/dataset_train.csv
```
