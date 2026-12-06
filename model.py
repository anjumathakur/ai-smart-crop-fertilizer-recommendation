from pathlib import Path

import pandas as pd
from sklearn.ensemble import RandomForestClassifier

FEATURES = ["nitrogen", "phosphorus", "potassium", "temperature", "humidity", "ph", "rainfall"]
DATA_PATH = Path(__file__).resolve().parents[1] / "data" / "crop_training_data.csv"


def train_model():
    """Train a small demo classifier from the bundled illustrative CSV."""
    if not DATA_PATH.exists():
        raise FileNotFoundError(f"Training data not found: {DATA_PATH}")
    frame = pd.read_csv(DATA_PATH)
    required = set(FEATURES + ["crop"])
    missing = required.difference(frame.columns)
    if missing:
        raise ValueError(f"Training data is missing columns: {sorted(missing)}")
    model = RandomForestClassifier(
        n_estimators=180, max_depth=8, random_state=42, class_weight="balanced"
    )
    model.fit(frame[FEATURES], frame["crop"])
    return model, frame


def explain_prediction(model, frame, values, crop_name):
    """Return simple, transparent signals supporting a model prediction."""
    crop_rows = frame[frame["crop"] == crop_name]
    explanations = []
    if not crop_rows.empty:
        medians = crop_rows[FEATURES].median()
        for feature in FEATURES:
            actual = float(values[feature])
            typical = float(medians[feature])
            delta = actual - typical
            direction = "above" if delta > 0 else "below" if delta < 0 else "close to"
            explanations.append(
                f"{feature.replace('_', ' ').title()} is {direction} the demo {crop_name} profile "
                f"(your value {actual:g}; profile median {typical:g})."
            )
    importances = sorted(
        zip(FEATURES, model.feature_importances_), key=lambda item: item[1], reverse=True
    )[:3]
    top_features = [f"{name.replace('_', ' ').title()} ({score:.0%})" for name, score in importances]
    return explanations[:3], top_features
