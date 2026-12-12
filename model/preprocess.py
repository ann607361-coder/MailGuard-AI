"""Email text preprocessing shared by training (notebook) and inference (app).

Every transformation applied to raw email text lives in this file, so the model
sees the same kind of input when it is trained and when it predicts.
TF-IDF vectorization is NOT done here: it is part of the saved scikit-learn
pipeline, so it is learned from the training data only.
"""

import re

# Target encoding used for training and for decoding predictions.
LABEL_TO_ID = {"ham": 0, "spam": 1}
ID_TO_LABEL = {label_id: label for label, label_id in LABEL_TO_ID.items()}

MAX_INPUT_CHARS = 100_000  # reject absurdly long input in the app

# Generic HTML tag removal (tags start with a letter, "/" or "!").
_HTML_TAG = re.compile(r"<[a-zA-Z/!][^<>]*>")
_WHITESPACE = re.compile(r"\s+")
_HAS_WORD_CHARACTER = re.compile(r"\w")


def clean_text(text: str) -> str:
    """Remove HTML tags and control characters, lowercase, and normalize whitespace."""
    if not isinstance(text, str):
        raise TypeError("text must be a string")

    # Remove HTML tags
    text = _HTML_TAG.sub(" ", text)

    # Remove control characters
    text = re.sub(r"[\x00-\x08\x0b-\x1f\x7f]", " ", text)

    # Normalize whitespace
    text = _WHITESPACE.sub(" ", text)

    # Convert to lowercase
    return text.lower().strip()


def build_model_input(subject: str, body: str) -> str:
    """Combine subject and body into the single cleaned string the model expects."""
    return clean_text(f"{subject} {body}")


def contains_text(model_input: str) -> bool:
    """True if the cleaned text has at least one letter or digit."""
    return bool(_HAS_WORD_CHARACTER.search(model_input))


def validate_email_fields(subject: str, body: str) -> None:
    """Raise TypeError / ValueError for input the model cannot classify."""
    for field_name, value in (("subject", subject), ("body", body)):
        if not isinstance(value, str):
            raise TypeError(f"Email {field_name} must be text, got {type(value).__name__}.")
    if not subject.strip() and not body.strip():
        raise ValueError("Please enter an email subject or body.")
    if len(subject) + len(body) > MAX_INPUT_CHARS:
        raise ValueError(f"Email is too long (maximum {MAX_INPUT_CHARS:,} characters).")
