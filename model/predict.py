"""Email spam / ham prediction using the calibrated MailGuard model."""

from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path

import joblib

from .preprocess import (
    ID_TO_LABEL,
    build_model_input,
    contains_text,
    validate_email_fields,
)

MODEL_PATH = Path(__file__).resolve().parent.parent / "artifacts" / "spam_model.joblib"


@dataclass
class PredictionResult:
    label: str
    confidence: float


@lru_cache(maxsize=1)
def load_model():
    if not MODEL_PATH.is_file():
        raise FileNotFoundError(f"Model file not found: {MODEL_PATH}")

    try:
        bundle = joblib.load(MODEL_PATH)
        pipeline = bundle.get("pipeline") if isinstance(bundle, dict) else None
        if pipeline is None or not hasattr(pipeline, "predict_proba"):
            raise ValueError("The model must be a calibrated classifier with predict_proba().")
        return bundle
    except Exception as error:
        raise RuntimeError(f"Could not load model: {error}") from error


def predict_email(subject, body):
    validate_email_fields(subject, body)
    text = build_model_input(subject, body)

    if not contains_text(text):
        raise ValueError("The email has no readable text to classify.")

    bundle = load_model()
    pipeline = bundle["pipeline"]
    info = bundle.get("info", {})

    probabilities = pipeline.predict_proba([text])[0]
    classes = list(pipeline.classes_)
    spam_probability = float(probabilities[classes.index(1)])

    threshold = float(info.get("probability_threshold", 0.5))
    prediction = 1 if spam_probability >= threshold else 0
    label = ID_TO_LABEL[prediction]
    confidence = spam_probability if prediction == 1 else 1.0 - spam_probability

    return PredictionResult(label, confidence)


def get_model_info():
    return load_model().get("info", {})
