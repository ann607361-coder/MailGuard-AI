"""Email spam / ham prediction."""

from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path

import joblib

from .preprocess import (
    ID_TO_LABEL,
    LABEL_TO_ID,
    build_model_input,
    contains_text,
    validate_email_fields,
)

MODEL_PATH = Path(__file__).resolve().parent.parent / "artifacts" / "spam_model.joblib"


@dataclass
class PredictionResult:
    label: str
    confidence: float = None


@lru_cache(maxsize=1)
def load_model():
    if not MODEL_PATH.is_file():
        raise FileNotFoundError(f"Model file not found: {MODEL_PATH}")

    try:
        bundle = joblib.load(MODEL_PATH)

        if not isinstance(bundle, dict) or not hasattr(bundle.get("pipeline"), "predict"):
            raise ValueError("Invalid model file.")

        return bundle

    except Exception as error:
        raise RuntimeError(f"Could not load model: {error}") from error


def predict_email(subject, body):
    validate_email_fields(subject, body)

    text = build_model_input(subject, body)

    if not contains_text(text):
        raise ValueError("The email has no readable text to classify.")

    pipeline = load_model()["pipeline"]

    prediction = int(pipeline.predict([text])[0])
    label = ID_TO_LABEL[prediction]

    confidence = None

    if hasattr(pipeline, "predict_proba"):
        probabilities = pipeline.predict_proba([text])[0]
        spam_index = list(pipeline.classes_).index(LABEL_TO_ID["spam"])

        spam_probability = probabilities[spam_index]

        confidence = (
            spam_probability if label == "spam"
            else 1 - spam_probability
        )

    return PredictionResult(label, confidence)


def get_model_info():
    return load_model().get("info", {})