import os
import pickle
import numpy as np
from prediction.feature_engineering import prepare_features

MODEL_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(MODEL_DIR, 'model.pkl')

def train_model(records, destination=None, category=None):
    X_raw, y_visitors, y_revenue, sorted_recs = prepare_features(records, destination, category)

    if len(sorted_recs) < 2:
        X_raw, y_visitors, y_revenue, sorted_recs = prepare_features(records, None, None)
        if len(sorted_recs) < 2:
            return False, 'Not enough data (need at least 2 records).', None

    means = X_raw.mean(axis=0)
    stds = X_raw.std(axis=0)
    stds[stds == 0] = 1
    X_norm = (X_raw - means) / stds

    X_b = np.c_[np.ones(X_norm.shape[0]), X_norm]
    theta_v = np.linalg.pinv(X_b.T @ X_b) @ X_b.T @ y_visitors
    theta_r = np.linalg.pinv(X_b.T @ X_b) @ X_b.T @ y_revenue

    pred_v = X_b @ theta_v
    pred_r = X_b @ theta_r
    mse_v = np.mean((y_visitors - pred_v) ** 2)
    mse_r = np.mean((y_revenue - pred_r) ** 2)

    model = {
        'theta_visitors': theta_v,
        'theta_revenue': theta_r,
        'means': means,
        'stds': stds,
        'mse_visitors': mse_v,
        'mse_revenue': mse_r,
        'n_samples': len(sorted_recs),
        'target_mean_visitors': float(np.mean(y_visitors)),
        'target_mean_revenue': float(np.mean(y_revenue))
    }

    with open(MODEL_PATH, 'wb') as f:
        pickle.dump(model, f)

    return True, f'Trained on {len(sorted_recs)} records.', model
