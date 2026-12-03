# Module 11: Data science in practice

Distributions at work on real tasks: exploring data, choosing and fitting a distribution, transforming skewed variables, and later outliers, drift, class imbalance, survival analysis, queueing and synthetic data.

## Lessons

| Lesson | Notebook | Interactive page | Status |
|---|---|---|---|
| 11_01 Exploratory analysis of distributions | [notebook](notebooks/11_01_eda_distributions.ipynb) | [page](html/11_01_eda_distributions.html) | done |
| 11_02 Fitting distributions | [notebook](notebooks/11_02_fitting_distributions.ipynb) | [page](html/11_02_fitting_distributions.html) | done |
| 11_03 Transformations: log, Box-Cox and Yeo-Johnson | [notebook](notebooks/11_03_transformations.ipynb) | [page](html/11_03_transformations.html) | done |
| 11_04 Outliers and heavy tails | [notebook](notebooks/11_04_outliers_heavy_tails.ipynb) | [page](html/11_04_outliers_heavy_tails.html) | done |
| 11_05 Data drift | [notebook](notebooks/11_05_data_drift.ipynb) | [page](html/11_05_data_drift.html) | done |
| 11_06 Class imbalance | [notebook](notebooks/11_06_class_imbalance.ipynb) | [page](html/11_06_class_imbalance.html) | done |
| 11_07 Survival analysis | [notebook](notebooks/11_07_survival_analysis.ipynb) | [page](html/11_07_survival_analysis.html) | done |
| 11_08 Queueing | [notebook](notebooks/11_08_queueing.ipynb) | [page](html/11_08_queueing.html) | done |
| 11_09 Synthetic data generation | [notebook](notebooks/11_09_synthetic_data_generation.ipynb) | [page](html/11_09_synthetic_data_generation.html) | done |

## Contents of the folders

- `notebooks/`: the lessons (executed, with outputs).
- `html/`: the interactive pages (calculators, simulators, 3D views).
- `figures/`: PNG exports of every notebook figure, in notebook order.
- `data/`: see its README.

## How to open

- Notebooks: open in VS Code or JupyterLab (run from the `notebooks/` folder; they import `common/style.py` from the repo root).
- Pages: double-click the HTML file (internet needed for KaTeX and 3D).

## Decisions

- Every method is written in NumPy and SciPy and checked by simulation; each lesson has several worked examples with numbers, 2D and 3D figures and an interactive page.
- Real data are reused from earlier modules where possible (restaurant tips, football results, mobile game retention).
- Prerequisites: Modules 02 (continuous distributions), 05 (sampling and the bootstrap) and 06 (estimation and tests).
