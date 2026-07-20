import os
import pickle
import numpy as np

MODEL_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(MODEL_DIR, 'model.pkl')

def load_model():
    if not os.path.exists(MODEL_PATH):
        return None
    with open(MODEL_PATH, 'rb') as f:
        return pickle.load(f)

def predict_visitors(model, features):
    X_norm = (features - model['means']) / model['stds']
    X_b = np.c_[np.ones(X_norm.shape[0]), X_norm]
    preds = X_b @ model['theta_visitors']
    return [max(0, int(round(p))) for p in preds]

def predict_revenue(model, features):
    X_norm = (features - model['means']) / model['stds']
    X_b = np.c_[np.ones(X_norm.shape[0]), X_norm]
    preds = X_b @ model['theta_revenue']
    return [max(0, round(p, 2)) for p in preds]

def get_confidence(model):
    mse = (model['mse_visitors'] + model['mse_revenue']) / 2
    target = (model['target_mean_visitors'] + model['target_mean_revenue']) / 2 if model['target_mean_visitors'] > 0 else 1
    rmse = np.sqrt(mse)
    cv = rmse / max(target, 1)
    confidence = max(0, min(100, round((1 - cv) * 100, 1)))
    n = model['n_samples']
    n_params = 7
    sample_ratio = min(n / n_params, 1.5)
    confidence = round(confidence * min(sample_ratio, 1.0), 1)
    return confidence
