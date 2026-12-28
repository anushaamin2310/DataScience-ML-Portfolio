# Methodology

## Research design
Quantitative, observational and predictive analysis. The intended empirical source is HESA Table 1. Synthetic data are used only to demonstrate code execution in this portfolio release.

## Unit of analysis
Provider × academic year × broad study level (undergraduate/postgraduate).

## Workflow
1. Validate provider, year, study level and count fields.
2. Check duplicates and missing values.
3. Plot enrolment trends by study level.
4. Construct lagged predictors from each provider-level series.
5. Hold out the final two observed years chronologically for each provider series.
6. Compare a last-observation naïve benchmark, linear trend and Random Forest.
7. Report mean absolute error (MAE) and root mean squared error (RMSE).

## Evaluation safeguards
Random train/test splitting is avoided because it can leak future information into training. The holdout is chronological. Metrics are reported separately by study level and model. The demonstration is not evidence that one method is best for real HESA data.

## Limitations
Synthetic demonstration data cannot support claims about actual UK enrolments. Real HESA data require careful interpretation of published definitions, rounding, provider continuity, missingness and collection changes. Short annual histories constrain model complexity. Forecast accuracy does not establish causality.
