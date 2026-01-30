import numpy as np
from sklearn.ensemble import IsolationForest

# Dummy training data (will be replaced with DB data later)
X_train = np.array([
    [200, 1, 300],
    [500, 2, 400],
    [800, 3, 600],
    [1200, 1, 700],
    [300, 2, 200],
    [15000, 10, 10000],  # anomaly
])

model = IsolationForest(
    n_estimators=100,
    contamination=0.1,
    random_state=42
)

model.fit(X_train)

def ml_risk_score(features: list[float]) -> float:
    """
    Returns anomaly score between 0 and 1
    """
    score = model.decision_function([features])[0]
    # Normalize: lower score = more anomalous
    normalized = max(0.0, min(1.0, 1 - score))
    return float(normalized)
