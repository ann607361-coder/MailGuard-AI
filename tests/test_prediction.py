"""Tests for model loading, prediction, and input handling."""

import sys
from pathlib import Path

import joblib
import pytest
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from model.predict import load_model, predict_email
from model.preprocess import MAX_INPUT_CHARS, build_model_input


TOY_TEXTS = [
    "meeting agenda project report schedule",
    "please review the attached project report",
    "schedule the team meeting for monday",
    "win free money prize now",
    "free prize claim your money now",
    "cheap pills free offer buy now",
]

TOY_LABELS = [0, 0, 0, 1, 1, 1]


# ---- Test model fixture ------------------------------------------------

@pytest.fixture
def toy_model(tmp_path, monkeypatch):
    """Create and load a small test model."""

    pipeline = Pipeline([
        ("tfidf", TfidfVectorizer()),
        ("classifier", MultinomialNB())
    ])

    pipeline.fit(TOY_TEXTS, TOY_LABELS)

    artifact_path = tmp_path / "toy_model.joblib"

    joblib.dump({
        "pipeline": pipeline,
        "info": {"model_name": "toy"}
    }, artifact_path)

    monkeypatch.setattr("model.predict.MODEL_PATH", artifact_path)
    load_model.cache_clear()

    yield pipeline

    load_model.cache_clear()


# ---- Model loading -----------------------------------------------------

def test_model_loads(toy_model):
    model = load_model()

    assert hasattr(model["pipeline"], "predict")
    assert model["info"]["model_name"] == "toy"


def test_missing_model_raises_error(tmp_path, monkeypatch):
    monkeypatch.setattr(
        "model.predict.MODEL_PATH",
        tmp_path / "missing.joblib"
    )

    load_model.cache_clear()

    with pytest.raises(FileNotFoundError, match="not found"):
        load_model()

    load_model.cache_clear()


def test_invalid_model_raises_error(tmp_path, monkeypatch):
    bad_file = tmp_path / "bad.joblib"
    joblib.dump({"something": "else"}, bad_file)

    monkeypatch.setattr("model.predict.MODEL_PATH", bad_file)
    load_model.cache_clear()

    with pytest.raises(RuntimeError, match="Could not load model"):
        load_model()

    load_model.cache_clear()


# ---- Prediction --------------------------------------------------------

def test_prediction_returns_label_and_confidence(toy_model):
    result = predict_email("project meeting", "report agenda")

    assert result.label in {"spam", "ham"}
    assert result.confidence is not None
    assert 0.0 <= result.confidence <= 1.0


def test_spam_and_ham_examples(toy_model):
    assert predict_email(
        "Free money",
        "win a prize now"
    ).label == "spam"

    assert predict_email(
        "Project meeting",
        "agenda for the report"
    ).label == "ham"


def test_prediction_uses_shared_preprocessing(toy_model):
    subject = "WIN <b>FREE</b> Money"
    body = "Claim   your prize NOW"

    text = build_model_input(subject, body)

    probabilities = toy_model.predict_proba([text])[0]
    spam_index = list(toy_model.classes_).index(1)

    expected_spam_probability = probabilities[spam_index]

    result = predict_email(subject, body)

    assert result.label == "spam"
    assert result.confidence == pytest.approx(
        expected_spam_probability
    )


# ---- Input validation --------------------------------------------------

@pytest.mark.parametrize(
    "subject, body",
    [
        ("", ""),
        ("   ", "\n\t "),
        ("", "   ")
    ]
)
def test_empty_input_is_rejected(toy_model, subject, body):
    with pytest.raises(ValueError, match="subject or body"):
        predict_email(subject, body)


@pytest.mark.parametrize(
    "subject, body",
    [
        (None, "text"),
        ("text", 123),
        (["a"], ["b"])
    ]
)
def test_non_text_input_is_rejected(toy_model, subject, body):
    with pytest.raises(TypeError):
        predict_email(subject, body)


def test_input_without_letters_or_digits_is_rejected(toy_model):
    with pytest.raises(ValueError, match="readable text"):
        predict_email("!!!", "??? ...")


def test_too_long_input_is_rejected(toy_model):
    with pytest.raises(ValueError, match="too long"):
        predict_email(
            "subject",
            "a" * (MAX_INPUT_CHARS + 1)
        )


# ---- Real trained model -----------------------------------------------

REAL_MODEL_PATH = (
    Path(__file__).resolve().parent.parent
    / "artifacts"
    / "spam_model.joblib"
)

requires_real_model = pytest.mark.skipif(
    not REAL_MODEL_PATH.exists(),
    reason="Run the training notebook first."
)


@requires_real_model
def test_real_model_loads():
    load_model.cache_clear()

    assert hasattr(load_model()["pipeline"], "predict")

    load_model.cache_clear()


@requires_real_model
def test_real_model_examples():
    spam = predict_email(
        "cheap viagra online pharmacy",
        "buy viagra and cialis with no prescription needed, "
        "lowest price, order now"
    )

    ham = predict_email(
        "gas nominations for monday",
        "Please confirm the pipeline gas nominations "
        "for the meter by noon. Thanks."
    )

    assert spam.label == "spam"
    assert ham.label == "ham"