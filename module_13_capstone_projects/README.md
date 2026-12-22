# Module 13: Capstone projects

End-to-end projects that combine the tools of the earlier modules: each one goes from a business question to data, a model, checks against theory and simulation, and a decision.

## Lessons

| Lesson | Notebook | Interactive page | Status |
|---|---|---|---|
| 13_01 A/B test end to end | [notebook](notebooks/13_01_ab_test_end_to_end.ipynb) | [page](html/13_01_ab_test_end_to_end.html) | done |
| 13_02 Spam classifier with naive Bayes | [notebook](notebooks/13_02_spam_classifier_naive_bayes.ipynb) | [page](html/13_02_spam_classifier_naive_bayes.html) | done |
| 13_03 Fraud and anomaly detector | [notebook](notebooks/13_03_fraud_anomaly_detector.ipynb) | [page](html/13_03_fraud_anomaly_detector.html) | done |
| 13_04 Bayesian bandit simulator | [notebook](notebooks/13_04_bayesian_bandit_simulator.ipynb) | [page](html/13_04_bayesian_bandit_simulator.html) | done |
| 13_05 VAE latent explorer | [notebook](notebooks/13_05_vae_latent_explorer.ipynb) | [page](html/13_05_vae_latent_explorer.html) | done |
| 13_06 Demand forecasting with count models | [notebook](notebooks/13_06_demand_forecasting_count_models.ipynb) | [page](html/13_06_demand_forecasting_count_models.html) | done |
| 13_07 Customer churn and lifetime value | [notebook](notebooks/13_07_customer_churn_survival.ipynb) | [page](html/13_07_customer_churn_survival.html) | done |
| 13_08 Hierarchical ratings and shrinkage | [notebook](notebooks/13_08_hierarchical_ratings_shrinkage.ipynb) | [page](html/13_08_hierarchical_ratings_shrinkage.html) | done |
| 13_09 Risk simulation: Value at Risk and expected shortfall | [notebook](notebooks/13_09_risk_simulation_var.ipynb) | [page](html/13_09_risk_simulation_var.html) | done |
| 13_10 Language model sampling: temperature, top-k and top-p | [notebook](notebooks/13_10_language_model_sampling.ipynb) | [page](html/13_10_language_model_sampling.html) | done |

## Contents of the folders

- `notebooks/`: the lessons (executed, with outputs).
- `html/`: the interactive pages (animations, calculators, 3D views).
- `figures/`: PNG exports of every notebook figure, in notebook order.
- `data/`: see its README.

## How to open

- Notebooks: open in VS Code or JupyterLab (run from the `notebooks/` folder; they import `common/style.py` from the repo root).
- Pages: double-click the HTML file (internet needed for KaTeX and 3D).

## Decisions

- Each lesson is explained in depth: "In plain words" cells after each derivation, three worked examples (the main one solved by hand, in code and by simulation), every claim verified by simulation.
- Pages are single self-contained files (vanilla JS and SVG) with animations where they help.
- Data are synthetic unless a lesson says otherwise.
