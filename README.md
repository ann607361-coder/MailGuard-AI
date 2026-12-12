# MailGuard AI

A machine learning system that classifies emails as **Spam** or **Ham** (legitimate).

Route Academy AI/ML Final Project **3.12: Spam Email Detection**.

## Objective

Build a machine learning model that detects spam emails using their subject and body text.

The project compares different classification algorithms, evaluates their performance, and provides a simple Streamlit web application where users can enter an email and receive a prediction with a confidence score.

**Scope:** Email spam classification only. There is no URL or link analysis, email account access, or database.

## Technologies

Python, pandas, NumPy, scikit-learn, TF-IDF, Multinomial Naive Bayes, Logistic Regression, Joblib, matplotlib, seaborn, Jupyter Notebook, Streamlit, pytest.

## Dataset

**Enron-Spam Dataset** (enron1 to enron6) by Metsis, Androutsopoulos and Paliouras (CEAS 2006).

The dataset contains real emails labelled as Ham or Spam.

The project uses the email subject and body for classification. Sender information is not available in the dataset.

Dataset source, structure, and limitations are documented in `data/README.md`.

## Model and Methodology

1. **Preprocessing:** Combine the email subject and body, remove HTML tags, convert text to lowercase, and normalize whitespace.
2. **Data Cleaning:** Remove duplicate emails and contradictory labels before splitting the data.
3. **Feature Extraction:** Use TF-IDF to convert email text into numerical features.
4. **Model Comparison:** Train and compare Multinomial Naive Bayes and Logistic Regression.
5. **Hyperparameter Tuning:** Use GridSearchCV with 5-fold stratified cross-validation and Spam F1-score.
6. **Evaluation:** Evaluate the selected model using accuracy, precision, recall, F1-score, and a confusion matrix.
7. **Model Export:** Save the complete fitted pipeline using Joblib.

The selected model is Logistic Regression with the following best parameters:

- C: 10
- N-gram range: (1, 1)

## Results

The selected Logistic Regression model achieved the following results:

| Metric                    | Result |
| ------------------------- | -----: |
| Test Accuracy             | 98.97% |
| Cross-Validation F1-score | 98.87% |
| Ham Precision             |    99% |
| Ham Recall                |    99% |
| Ham F1-score              |    99% |
| Spam Precision            |    98% |
| Spam Recall               |    99% |
| Spam F1-score             |    99% |

The model achieved strong classification performance on the held-out test dataset.

## Project Structure

```text
MailGuard-AI/
├── app.py
├── model/
│   ├── __init__.py
│   ├── preprocess.py
│   └── predict.py
├── training/
│   ├── preprocessing.ipynb
│   └── spam_detection.ipynb
├── artifacts/
│   └── spam_model.joblib
├── data/
│   └── README.md
├── tests/
│   └── test_prediction.py
├── requirements.txt
├── CONTRIBUTIONS.md
├── README.md
└── .gitignore
```

## Main Components

- **app.py:** Streamlit web interface for entering emails and displaying predictions.
- **model/preprocess.py:** Text preprocessing and input validation.
- **model/predict.py:** Loads the trained model, performs email classification, and returns the prediction and confidence.
- **training/spam_detection.ipynb:** Dataset preparation, model training, comparison, tuning, and evaluation.
- **artifacts/spam_model.joblib:** Saved trained model pipeline.
- **tests/test_prediction.py:** Automated tests for model loading, prediction, and input validation.

## Installation

Requires Python 3.10 or newer.

```bash
git clone <your-repository-url>
cd MailGuard-AI

python -m venv .venv

# Windows
.venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

## Run the Training Notebook

```bash
jupyter notebook training/spam_detection.ipynb
```

Run all notebook cells from top to bottom.

The notebook downloads the dataset and performs preprocessing, training, evaluation, and model export.

The trained model is saved to:

```text
artifacts/spam_model.joblib
```

## Run the Streamlit Application

Make sure the trained model exists in the `artifacts` folder.

Run:

```bash
streamlit run app.py
```

The application allows users to:

- Enter an email subject.
- Enter an email body.
- Classify the email as Spam or Ham.
- View the prediction confidence.
- Receive validation messages for empty or invalid input.

The application loads the saved model and does not perform training.

## Run Tests

Run the automated tests using:

```bash
python -m pytest tests/test_prediction.py -v
```

The test suite checks:

- Model loading.
- Missing or invalid model files.
- Spam and Ham predictions.
- Prediction confidence.
- Shared text preprocessing.
- Empty and invalid inputs.
- Input length validation.
- Loading and testing the real trained model.

**Latest test results:**

- 16 passed
- 0 failed
- 0 skipped

## Project Work

This project was completed individually. All stages, including dataset preparation, data preprocessing, model development, training, evaluation, testing, and Streamlit application development, were carried out independently.

## Deployed Application

Not deployed yet.

The application can optionally be deployed using Streamlit Community Cloud.

The repository must include the trained model file:

```text
artifacts/spam_model.joblib
```

Deployment link: `<deployed-app-url>`

## Limitations

- The model is trained on the Enron-Spam dataset, which contains older business emails and spam messages.
- Performance may differ when classifying modern emails from other sources.
- The model is trained primarily on English emails and is not specifically trained for Arabic email classification.
- Only the email subject and body are used.
- Prediction confidence represents the model's probability estimate and does not guarantee correctness.

## Requirements Checklist

| Requirement                                    | Location                                            |
| ---------------------------------------------- | --------------------------------------------------- |
| Notebook sections 1–7                          | `training/spam_detection.ipynb`                     |
| Dataset loading and exploration                | Notebook sections 2–3                               |
| Data preprocessing and train/test split        | Notebook section 4, `model/preprocess.py`           |
| TF-IDF feature extraction                      | Notebook section 5                                  |
| Naive Bayes and Logistic Regression comparison | Notebook section 5                                  |
| Hyperparameter tuning and cross-validation     | Notebook section 5                                  |
| Model evaluation and confusion matrix          | Notebook section 6                                  |
| Model export using Joblib                      | Notebook section 7                                  |
| Streamlit application                          | `app.py`                                            |
| Model loading and prediction                   | `model/predict.py`                                  |
| Shared preprocessing and validation            | `model/preprocess.py`                               |
| Automated tests                                | `tests/test_prediction.py`                          |
| Project documentation and dependencies         | `README.md`, `CONTRIBUTIONS.md`, `requirements.txt` |
