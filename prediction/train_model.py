import os
import json
import joblib
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, 'random_forest.pkl')
METRICS_PATH = os.path.join(BASE_DIR, 'model_metrics.json')


def generate_training_data(n_samples=2000):
    np.random.seed(42)
    faculty_ids = np.random.randint(1, 11, n_samples)
    day_of_week = np.random.randint(0, 5, n_samples)
    slot_index = np.random.randint(0, 8, n_samples)
    has_scheduled_class = np.random.choice([0, 1], size=n_samples, p=[0.45, 0.55])
    past_attendance_rate = np.round(np.random.uniform(0.75, 1.0, n_samples), 2)

    prob_available = (
        (1 - has_scheduled_class) * 0.78
        + (past_attendance_rate - 0.75) * 0.6
        - (slot_index == 0) * 0.08
        - (day_of_week == 4) * (slot_index >= 6) * 0.15
    )
    prob_available = np.clip(prob_available, 0.05, 0.95)
    is_available = np.random.binomial(1, prob_available)

    features = np.column_stack((
        faculty_ids,
        day_of_week,
        slot_index,
        has_scheduled_class,
        past_attendance_rate,
    ))
    return features, is_available


def train():
    X, y = generate_training_data()

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    clf = RandomForestClassifier(n_estimators=120, max_depth=8, random_state=42)
    clf.fit(X_train, y_train)

    y_pred = clf.predict(X_test)
    metrics = {
        'accuracy': round(float(accuracy_score(y_test, y_pred)) * 100, 2),
        'precision': round(float(precision_score(y_test, y_pred)) * 100, 2),
        'recall': round(float(recall_score(y_test, y_pred)) * 100, 2),
        'f1_score': round(float(f1_score(y_test, y_pred)) * 100, 2),
        'estimators': 120,
        'training_samples': int(len(X_train)),
    }

    joblib.dump(clf, MODEL_PATH)
    with open(METRICS_PATH, 'w') as f:
        json.dump(metrics, f, indent=2)

    print(f"Model saved to {MODEL_PATH}")
    print("Model Performance:", metrics)


if __name__ == '__main__':
    train()
