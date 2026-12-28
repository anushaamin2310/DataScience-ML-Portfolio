from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "illustrative_synthetic_panel.csv"
REPORTS = ROOT / "reports"
FIGURES = ROOT / "figures"
REPORTS.mkdir(exist_ok=True)
FIGURES.mkdir(exist_ok=True)

df = pd.read_csv(DATA)
required = {"provider_id", "provider_name", "year", "level_group", "enrolments"}
missing = required - set(df.columns)
if missing:
    raise ValueError(f"Missing required columns: {sorted(missing)}")
if df[list(required)].isnull().any().any():
    raise ValueError("Missing values found in required fields.")
if (df["enrolments"] < 0).any():
    raise ValueError("Negative enrolment values found.")
if df.duplicated(["provider_id", "year", "level_group"]).any():
    raise ValueError("Duplicate provider-year-level records found.")

# Exploratory trend chart (demonstration data only).
annual = df.groupby(["year", "level_group"], as_index=False)["enrolments"].sum()
fig, ax = plt.subplots(figsize=(9, 5))
for level, group in annual.groupby("level_group"):
    ax.plot(group["year"], group["enrolments"], marker="o", label=level.title())
ax.set(title="Illustrative enrolment trends (synthetic data)",
       xlabel="Academic year (start year)", ylabel="Synthetic enrolment count")
ax.legend()
ax.grid(alpha=0.25)
fig.tight_layout()
fig.savefig(FIGURES / "synthetic_enrolment_trends.png", dpi=180)
plt.close(fig)

results = []
for (provider, level), g in df.groupby(["provider_id", "level_group"]):
    g = g.sort_values("year").reset_index(drop=True)
    if len(g) < 7:
        continue
    # Last two observations are held out in chronological order.
    train = g.iloc[:-2].copy()
    test = g.iloc[-2:].copy()
    y_train = train["enrolments"].to_numpy()
    y_test = test["enrolments"].to_numpy()
    x_train = np.arange(len(train)).reshape(-1, 1)
    x_test = np.arange(len(train), len(train)+len(test)).reshape(-1, 1)

    predictions = {
        "Naive": np.repeat(y_train[-1], len(test)),
        "LinearTrend": np.maximum(0, LinearRegression().fit(x_train, y_train).predict(x_test))
    }

    # Random Forest trained using lagged values; test lags are updated sequentially
    # with the preceding observed value, representing one-step-ahead evaluation.
    train_features = train.copy()
    train_features["lag1"] = train_features["enrolments"].shift(1)
    train_features["lag2"] = train_features["enrolments"].shift(2)
    train_features["year_index"] = train_features["year"] - g["year"].min()
    train_features = train_features.dropna()
    if len(train_features) >= 4:
        features = ["year_index", "lag1", "lag2"]
        model = RandomForestRegressor(n_estimators=250, min_samples_leaf=2,
                                      random_state=42)
        model.fit(train_features[features], train_features["enrolments"])
        history = list(y_train)
        rf_preds = []
        for _, row in test.iterrows():
            feat = pd.DataFrame([{
                "year_index": row["year"] - g["year"].min(),
                "lag1": history[-1],
                "lag2": history[-2]
            }])
            pred = max(0, float(model.predict(feat)[0]))
            rf_preds.append(pred)
            history.append(float(row["enrolments"]))
        predictions["RandomForest"] = np.array(rf_preds)

    for model_name, pred in predictions.items():
        results.append({
            "provider_id": provider,
            "level_group": level,
            "model": model_name,
            "test_observations": len(test),
            "MAE": mean_absolute_error(y_test, pred),
            "RMSE": mean_squared_error(y_test, pred) ** 0.5
        })

metrics = pd.DataFrame(results)
metrics.to_csv(REPORTS / "forecast_metrics_by_series.csv", index=False)
summary = metrics.groupby(["level_group", "model"], as_index=False)[["MAE", "RMSE"]].mean()
summary.to_csv(REPORTS / "model_comparison_summary.csv", index=False)

fig, ax = plt.subplots(figsize=(9, 5))
summary.pivot(index="model", columns="level_group", values="MAE").plot(
    kind="bar", ax=ax)
ax.set(title="Mean absolute error by model (synthetic demonstration)",
       xlabel="Model", ylabel="Mean absolute error")
ax.grid(axis="y", alpha=0.25)
fig.tight_layout()
fig.savefig(FIGURES / "synthetic_model_comparison.png", dpi=180)
plt.close(fig)

(REPORTS / "run_note.txt").write_text(
    "This run used illustrative synthetic data only. "
    "Do not describe these metrics as HESA findings.\n",
    encoding="utf-8"
)
print("Analysis completed.")
print("\\nMODEL COMPARISON (SYNTHETIC DEMONSTRATION DATA)")
print(summary.to_string(index=False))
print("\\nOutputs: reports/ and figures/")
