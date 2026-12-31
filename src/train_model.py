"""Train and evaluate population prediction models for Milestone 2."""
from pathlib import Path
import json
import joblib
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.dummy import DummyRegressor
from sklearn.ensemble import RandomForestRegressor
from sklearn.impute import SimpleImputer
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data/processed/countries_features.csv"
MODEL_DIR = ROOT / "models"
REPORT_DIR = ROOT / "reports"
PREDICTION_DIR = ROOT / "data/predictions"
# Do not use population_density or population_category as predictors: both directly
# contain information derived from the target and would cause target leakage.
NUMERIC = ["log_area", "num_official_languages", "num_bordering_countries", "num_currencies", "has_capital", "area_per_border"]
CATEGORICAL = ["region", "subregion", "landlocked"]
FEATURES = NUMERIC + CATEGORICAL
TARGET = "log_population"


def make_pipeline(estimator):
    numeric = Pipeline([("imputer", SimpleImputer(strategy="median"))])
    categorical = Pipeline([
        ("imputer", SimpleImputer(strategy="most_frequent")),
        ("onehot", OneHotEncoder(handle_unknown="ignore")),
    ])
    prep = ColumnTransformer([
        ("num", numeric, NUMERIC),
        ("cat", categorical, CATEGORICAL),
    ])
    return Pipeline([("preprocess", prep), ("model", estimator)])


def metrics(y_true, y_pred):
    return {
        "mae_log_population": float(mean_absolute_error(y_true, y_pred)),
        "rmse_log_population": float(np.sqrt(mean_squared_error(y_true, y_pred))),
        "r2_log_population": float(r2_score(y_true, y_pred)),
        "mae_population_approx": float(np.mean(np.abs(np.expm1(y_true) - np.expm1(y_pred)))),
    }


if __name__ == "__main__":
    MODEL_DIR.mkdir(exist_ok=True)
    REPORT_DIR.mkdir(exist_ok=True)
    PREDICTION_DIR.mkdir(parents=True, exist_ok=True)
    df = pd.read_csv(DATA)
    df = df[df["population"].gt(0)].copy()
    df[TARGET] = np.log1p(df["population"])
    X, y = df[FEATURES], df[TARGET]
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    baseline = make_pipeline(DummyRegressor(strategy="median"))
    model = make_pipeline(RandomForestRegressor(n_estimators=300, min_samples_leaf=2, random_state=42, n_jobs=-1))
    baseline.fit(X_train, y_train)
    model.fit(X_train, y_train)
    baseline_metrics = metrics(y_test, baseline.predict(X_test))
    model_metrics = metrics(y_test, model.predict(X_test))

    joblib.dump({"pipeline": model, "features": FEATURES, "numeric": NUMERIC, "categorical": CATEGORICAL, "target": TARGET}, MODEL_DIR / "population_model.joblib")
    prediction = model.predict(X_test)
    out = df.loc[X_test.index, ["country_name", "population", "region"]].copy()
    out["predicted_population"] = np.maximum(0, np.expm1(prediction)).round().astype("int64")
    out.to_csv(PREDICTION_DIR / "test_predictions.csv", index=False)
    report = {
        "target": "Population (modeled as log1p(population))",
        "task": "Regression",
        "train_rows": int(len(X_train)), "test_rows": int(len(X_test)),
        "features": FEATURES,
        "baseline_dummy_median": baseline_metrics,
        "random_forest": model_metrics,
        "interpretation": "Lower MAE/RMSE is better; R2 closer to 1 indicates better fit. Metrics are on log population except mae_population_approx."
    }
    (REPORT_DIR / "model_metrics.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(json.dumps(report, indent=2))
