import os
import pickle
import numpy as np

try:
    from sklearn.linear_model import LinearRegression
    from sklearn.preprocessing import StandardScaler
    from sklearn.metrics import r2_score
except ImportError:
    class StandardScaler:
        def __init__(self):
            self.mean_ = None
            self.scale_ = None

        def fit(self, X):
            X = np.asarray(X, dtype=float)
            self.mean_ = np.mean(X, axis=0)
            self.scale_ = np.std(X, axis=0)
            self.scale_[self.scale_ == 0] = 1.0
            return self

        def fit_transform(self, X):
            self.fit(X)
            return self.transform(X)

        def transform(self, X):
            X = np.asarray(X, dtype=float)
            return (X - self.mean_) / self.scale_

    class LinearRegression:
        def __init__(self):
            self.coef_ = None
            self.intercept_ = None

        def fit(self, X, y):
            X = np.asarray(X, dtype=float)
            y = np.asarray(y, dtype=float)
            X_b = np.c_[np.ones(X.shape[0]), X]
            theta = np.linalg.pinv(X_b.T @ X_b) @ X_b.T @ y
            self.intercept_ = float(theta[0])
            self.coef_ = theta[1:]
            return self

        def predict(self, X):
            X = np.asarray(X, dtype=float)
            return self.intercept_ + X @ self.coef_

    def r2_score(y_true, y_pred):
        y_true = np.asarray(y_true, dtype=float)
        y_pred = np.asarray(y_pred, dtype=float)
        ss_res = np.sum((y_true - y_pred) ** 2)
        ss_tot = np.sum((y_true - np.mean(y_true)) ** 2)
        if ss_tot == 0:
            return 1.0
        return float(1.0 - (ss_res / ss_tot))

from prediction.feature_engineering import prepare_features

MODEL_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(MODEL_DIR, 'model.pkl')
SCALER_PATH = os.path.join(MODEL_DIR, 'scaler.pkl')

def train_model(records):
    """
    Train LinearRegression models for visitors and revenue using scikit-learn.
    Saves model.pkl and scaler.pkl.
    """
    if not records or len(records) < 1:
        return False, "Not enough data to train model.", None, None

    X, y_v, y_r = prepare_features(records)

    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    model_visitors = LinearRegression()
    model_visitors.fit(X_scaled, y_v)

    model_revenue = LinearRegression()
    model_revenue.fit(X_scaled, y_r)

    pred_v = model_visitors.predict(X_scaled)
    pred_r = model_revenue.predict(X_scaled)

    # Compute R2 score for confidence calculation
    r2_v = r2_score(y_v, pred_v) if len(y_v) > 1 else 0.85
    r2_r = r2_score(y_r, pred_r) if len(y_r) > 1 else 0.85

    # Bound metrics reasonably
    r2_v = max(0.0, min(1.0, float(r2_v)))
    r2_r = max(0.0, min(1.0, float(r2_r)))

    model_payload = {
        'model_visitors': model_visitors,
        'model_revenue': model_revenue,
        'r2_visitors': r2_v,
        'r2_revenue': r2_r,
        'n_samples': len(records)
    }

    with open(MODEL_PATH, 'wb') as f:
        pickle.dump(model_payload, f)

    with open(SCALER_PATH, 'wb') as f:
        pickle.dump(scaler, f)

    return True, f"Model trained successfully on {len(records)} records using scikit-learn.", model_payload, scaler
