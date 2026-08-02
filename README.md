# HR Analytics Dashboard — Employee Attrition Analysis

A complete HR analytics portfolio project: a realistic synthetic dataset, a full analysis notebook, and an interactive filterable dashboard.

## Files

| File | What it is |
|---|---|
| `HR_Employee_Data.csv` | 1,500-row synthetic employee dataset (demographics, pay, tenure, satisfaction, attrition) |
| `HR_Analytics_Notebook.ipynb` | Full pandas analysis — KPIs, attrition drivers, compensation, correlation, findings & recommendations |
| `HR_Analytics_Dashboard.html` | Interactive dashboard (Plotly) — filter by department/gender/overtime, open in any browser, no install needed |
| `generate_data.py` | Regenerate the dataset (change `N` or the random seed for a different sample) |
| `build_metrics.py` | Recomputes KPIs/aggregates from the CSV |

## How to use this for your portfolio

1. **Dashboard** — open `HR_Analytics_Dashboard.html` directly in a browser. Everything is self-contained (data is embedded), so you can host it on GitHub Pages, share the file directly, or screen-record it for a resume/LinkedIn post.
2. **Notebook** — this is the piece that shows your *thinking*, not just the output. Walk through it in an interview: it goes from data cleaning → KPIs → driver analysis → recommendations, which mirrors how a real analyst would work an HR attrition problem.
3. **Dataset** — regenerate with `python3 generate_data.py` if you want a different sample size or want to introduce your own patterns to analyze.

## The story the data tells

Overall attrition sits around 25% (elevated on purpose, so there's real signal to find). The analysis traces it back to three main drivers:
- **Overtime** is the single strongest behavioral predictor of attrition.
- **Low job satisfaction + poor work-life balance** compound the overtime effect.
- **New hires (0-1 year tenure)** are a distinct at-risk group separate from burnout — pointing to an onboarding problem, not just a workload problem.

## Extending this project

- Add a predictive model (logistic regression / random forest) to score individual attrition risk — great next step to show ML skills on top of the analytics.
- Swap in real company data (with PII removed) once you have access.
- Deploy the dashboard as a live Streamlit or Dash app instead of a static HTML file if you want server-side filtering.

## Note on the data

This is a **synthetic dataset** generated to reflect realistic HR patterns and correlations (not scraped or sourced from a real company) — safe to use publicly in a portfolio.
