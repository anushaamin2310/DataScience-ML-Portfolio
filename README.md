# UK Higher Education Enrolment Forecasting

**Research portfolio project | Applied Data Science, Forecasting and Model Evaluation**

This repository demonstrates a reproducible workflow for analysing and forecasting provider-level undergraduate and postgraduate enrolments. It includes data validation, exploratory analysis, benchmark/statistical/ML model comparison, chronological evaluation and visualisation.

> **Data transparency:** The included `data/illustrative_synthetic_panel.csv` is entirely synthetic and exists only to make the code runnable immediately. It is not HESA data, does not represent real universities and must not be cited as an empirical finding about UK higher education. The HESA empirical stage is documented as the next step and is not claimed as completed.

## Research questions
1. How accurately can provider-level undergraduate and postgraduate enrolments be forecast one academic year ahead?
2. How do naïve and trend benchmarks compare with machine-learning models?
3. Does forecast error differ between undergraduate and postgraduate series?
4. What are the limitations of short provider-level histories and changing data definitions?

## Run in under five minutes
```bash
python -m pip install -r requirements.txt
python src/run_analysis.py
```
Outputs are saved in `reports/` and `figures/`.

## Methods
- Last-observation naïve benchmark
- Linear trend
- Random Forest regression using lagged enrolment features
- Chronological holdout: final two years per provider series
- MAE and RMSE

The synthetic dataset is deliberately suitable for demonstrating the pipeline. The script reports metrics on this illustrative dataset only.

## HESA empirical extension
Primary intended source: [HESA Table 1 – HE student entrants and enrolments by provider](https://www.hesa.ac.uk/data-and-analysis/students/table-1).

Before replacing the demonstration data with HESA data:
1. Download the official source data and read its accompanying notes/metadata.
2. Confirm exact column names and category definitions.
3. Filter enrolments (not entrants) and map exact HESA study-level categories.
4. Check provider continuity, missingness, duplicates, rounding and the Data Futures collection transition.
5. Re-run chronological evaluation and report only verified HESA results.

## Research integrity and limitations
This is a portfolio prototype and research workflow demonstration, not a completed HESA study, peer-reviewed publication or official forecast. Synthetic results cannot support substantive conclusions about UK universities. Short annual histories constrain model complexity; ML should only be retained if it improves properly validated performance. No causal effects are estimated.

## Repository structure
- `data/illustrative_synthetic_panel.csv` – synthetic demonstration data
- `src/run_analysis.py` – complete executable pipeline
- `reports/` – generated metrics and summary
- `figures/` – generated visualisations
- `research/` – proposal and methodology
- `tests/` – basic data integrity tests
