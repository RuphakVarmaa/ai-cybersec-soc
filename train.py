import os
import joblib
from sklearn.ensemble import RandomForestClassifier, IsolationForest
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report

from data.simulate import generate_dataset, FEATURE_COLUMNS

MODEL_DIR = os.path.join(os.path.dirname(__file__), "models")


def main():
    os.makedirs(MODEL_DIR, exist_ok=True)
    df = generate_dataset()
    X = df[FEATURE_COLUMNS]
    y = df["label"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, stratify=y, random_state=42
    )

    rf = RandomForestClassifier(n_estimators=120, random_state=42, n_jobs=-1)
    rf.fit(X_train, y_train)
    print("Random Forest report:")
    print(classification_report(y_test, rf.predict(X_test)))

    iso = IsolationForest(
        n_estimators=120, contamination=0.2, random_state=42, n_jobs=-1
    )
    iso.fit(X_train[y_train == 0])

    joblib.dump(rf, os.path.join(MODEL_DIR, "random_forest.joblib"))
    joblib.dump(iso, os.path.join(MODEL_DIR, "isolation_forest.joblib"))
    joblib.dump(FEATURE_COLUMNS, os.path.join(MODEL_DIR, "feature_columns.joblib"))
    print(f"Saved models to {MODEL_DIR}")


if __name__ == "__main__":
    main()
