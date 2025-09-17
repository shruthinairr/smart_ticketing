# ModelPredict/predictor.py
import os
import joblib
import numpy as np

# Load pkl files from models/ folder (relative to repo)
BASE_DIR = os.path.dirname(os.path.dirname(__file__))  # repo root
MODEL_DIR = os.path.join(BASE_DIR, "models")

vectorizer = joblib.load(os.path.join(MODEL_DIR, "vectorizer.pkl"))
ci_model = joblib.load(os.path.join(MODEL_DIR, "ci_model.pkl"))
cat_model = joblib.load(os.path.join(MODEL_DIR, "cat_model.pkl"))

def predict_incident(title, description):
    text = (title or "") + " " + (description or "")
    X_vec = vectorizer.transform([text])

    # CI prediction
    ci_pred = ci_model.predict(X_vec)[0]
    ci_prob = np.max(ci_model.predict_proba(X_vec))

    # Category prediction
    cat_pred = cat_model.predict(X_vec)[0]
    cat_prob = np.max(cat_model.predict_proba(X_vec))

    return {
        "Predicted_CI": ci_pred,
        "CI_Confidence": round(float(ci_prob), 3),
        "Predicted_Category": cat_pred,
        "Category_Confidence": round(float(cat_prob), 3),
    }

