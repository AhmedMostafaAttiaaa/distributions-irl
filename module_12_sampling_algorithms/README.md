# Module 12: Sampling algorithms

How a computer turns uniform random numbers into draws from any distribution, and how it estimates averages and integrals with them: inverse-transform and Box-Muller sampling, rejection and importance sampling, Monte Carlo integration and variance reduction, MCMC and its variants.

## Lessons

| Lesson | Notebook | Interactive page | Status |
|---|---|---|---|
| 12_01 Inverse-transform sampling and Box-Muller | [notebook](notebooks/12_01_inverse_transform_box_muller.ipynb) | [page](html/12_01_inverse_transform_box_muller.html) | done |
| 12_02 Rejection sampling | [notebook](notebooks/12_02_rejection_sampling.ipynb) | [page](html/12_02_rejection_sampling.html) | done |
| 12_03 Importance sampling | [notebook](notebooks/12_03_importance_sampling.ipynb) | [page](html/12_03_importance_sampling.html) | done |
| 12_04 Monte Carlo integration | [notebook](notebooks/12_04_monte_carlo_integration.ipynb) | [page](html/12_04_monte_carlo_integration.html) | done |
| 12_05 Variance reduction | [notebook](notebooks/12_05_variance_reduction.ipynb) | [page](html/12_05_variance_reduction.html) | done |
| 12_06 Sampling discrete distributions and the alias method | [notebook](notebooks/12_06_sampling_discrete_alias.ipynb) | [page](html/12_06_sampling_discrete_alias.html) | done |
| 12_07 Metropolis-Hastings and diagnostics | [notebook](notebooks/12_07_metropolis_hastings_diagnostics.ipynb) | [page](html/12_07_metropolis_hastings_diagnostics.html) | done |
| 12_08 Gibbs Sampling | [notebook](notebooks/12_08_gibbs_sampling.ipynb) | [page](html/12_08_gibbs_sampling.html) | done |
| 12_09 Hamiltonian Monte Carlo | [notebook](notebooks/12_09_hamiltonian_monte_carlo.ipynb) | [page](html/12_09_hamiltonian_monte_carlo.html) | done |
| 12_10 Sequential Monte Carlo | [notebook](notebooks/12_10_sequential_monte_carlo.ipynb) | [page](html/12_10_sequential_monte_carlo.html) | done |

## Contents of the folders

- `notebooks/`: the lessons (executed, with outputs).
- `html/`: the interactive pages (calculators, simulators, 3D views).
- `figures/`: PNG exports of every notebook figure, in notebook order.
- `data/`: see its README.

## How to open

- Notebooks: open in VS Code or JupyterLab (run from the `notebooks/` folder; they import `common/style.py` from the repo root).
- Pages: double-click the HTML file (internet needed for KaTeX and 3D).

## Decisions

- Every algorithm is written from scratch in NumPy and checked against SciPy and by simulation; each lesson has several worked examples with numbers, 2D and 3D figures and an interactive page.
- Real data are reused from earlier modules where a lesson needs them (restaurant tips, mobile game retention).
- Prerequisites: Modules 01 and 02 (distributions), 05 (sampling, Monte Carlo and the bootstrap), 07 (MCMC basics).
