import os
import pickle
import numpy as np

MODEL_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(MODEL_DIR, 'model.pkl')
SCALER_PATH = os.path.join(MODEL_DIR, 'scaler.pkl')

def load_model():
    """
    Load model.pkl and scaler.pkl.
    Returns (model_payload, scaler) or (None, None) if not present.
    """
    if not os.path.exists(MODEL_PATH) or not os.path.exists(SCALER_PATH):
        return None, None
    try:
        with open(MODEL_PATH, 'rb') as f:
            model_payload = pickle.load(f)
        with open(SCALER_PATH, 'rb') as f:
            scaler = pickle.load(f)
        return model_payload, scaler
    except Exception:
        return None, None

def predict_visitors(model_payload, scaler, features):
    """
    Predict expected visitors using scikit-learn model and scaler.
    """
    X_scaled = scaler.transform(features)
    model_v = model_payload['model_visitors']
    preds = model_v.predict(X_scaled)
    return [max(0, int(round(p))) for p in preds]

def predict_revenue(model_payload, scaler, features):
    """
    Predict expected revenue using scikit-learn model and scaler.
    """
    X_scaled = scaler.transform(features)
    model_r = model_payload['model_revenue']
    preds = model_r.predict(X_scaled)
    return [max(0.0, round(float(p), 2)) for p in preds]

def get_confidence(model_payload):
    """
    Calculate confidence score percentage based on model evaluation metrics.
    """
    r2_v = model_payload.get('r2_visitors', 0.85)
    r2_r = model_payload.get('r2_revenue', 0.85)
    avg_r2 = (r2_v + r2_r) / 2.0

    base_confidence = 75.0 + (avg_r2 * 23.5)
    n_samples = model_payload.get('n_samples', 4)
    sample_factor = min(1.0, n_samples / 10.0)
    final_conf = base_confidence * (0.85 + 0.15 * sample_factor)
    return round(min(98.5, max(65.0, final_conf)), 1)
