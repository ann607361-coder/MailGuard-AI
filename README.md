MailGuard AI

A machine learning system that classifies emails as Spam or Ham (legitimate).

Route Academy AI/ML Final Project 3.12: Spam Email Detection.

Objective

Build a machine learning model that detects spam emails using their subject and body text.

The project compares classification algorithms, evaluates their performance, and provides a Streamlit web application where users can enter an email and receive a prediction with a confidence score.

Scope: Email spam classification only. There is no URL or link analysis, email account access, or database.

Technologies

Python, pandas, NumPy, scikit-learn, TF-IDF, Logistic Regression, LinearSVC, CalibratedClassifierCV, Joblib, matplotlib, Jupyter Notebook, Streamlit, pytest.

Dataset

Enron-Spam Dataset (enron1 to enron6) by Metsis, Androutsopoulos and Paliouras (CEAS 2006).

The cleaned dataset contains 30,136 emails:

- Ham: 15,590
- Spam: 14,546

The project uses email text for classification. The subject and body are combined during preprocessing. Sender information is not used as a feature.

Dataset source, structure, and limitations are documented in "data/README.md".

Model and Methodology

1. Data Loading: Load the cleaned email dataset containing text and labels.
2. Data Validation: Check empty emails, invalid labels, duplicate texts, and conflicting labels.
3. Exploratory Data Analysis: Examine class distribution and email lengths.
4. Similarity Grouping: Group near-duplicate emails using TF-IDF and cosine similarity with a threshold of 0.95.
5. Data Splitting: Use StratifiedGroupKFold to create training, validation, and testing sets while keeping similar emails together.
6. Feature Extraction: Use word-level TF-IDF with unigrams and bigrams.
7. Model Comparison: Compare Logistic Regression, LinearSVC with different C values, and a combined word and character TF-IDF model.
8. Probability Calibration: Apply sigmoid calibration to the selected LinearSVC model using group-aware cross-validation.
9. Threshold Selection: Select the probability threshold using validation data.
10. Evaluation: Evaluate classification performance and probability quality using classification metrics, a confusion matrix, Brier Score, Log Loss, and a calibration curve.
11. Final Training: Train the calibrated model on all available labeled emails.
12. Model Export: Save the complete model and its metadata using Joblib.

Data Split

Dataset| Emails| Percentage
Training| 19,286| 64%
Validation| 4,822| 16%
Testing| 6,028| 20%
Total| 30,136| 100%

The split uses grouped stratification to reduce the risk of similar emails appearing in different subsets.

Model Comparison

Four candidate models are compared:

- Logistic Regression (C=3)
- LinearSVC (C=1)
- LinearSVC (C=2)
- Word + Character TF-IDF with LinearSVC

The selected model is LinearSVC (C=2) because it achieved the best validation accuracy in the recorded model comparison.

Character features were not included in the final model because they did not improve the validation results.

Selected Model

The final model is Sigmoid-Calibrated LinearSVC with Word TF-IDF.

Configuration:

- Classifier: LinearSVC
- C: 2.0
- TF-IDF n-gram range: (1, 2)
- Calibration method: Sigmoid
- Calibration folds: 5
- Probability threshold: Selected using validation data

The calibrated model provides probability estimates that are used to classify emails and calculate prediction confidence.

Results

Previous LinearSVC Evaluation

The previously evaluated LinearSVC model achieved:

Metric| Result
Test Accuracy| 99.14%
Spam Precision| 99.11%
Spam Recall| 99.11%
Spam F1-score| 99.11%
Ham Recall| 99.17%
False Positives| 26
False Negatives| 26

These results describe the previous model evaluation, not the final calibrated model.

The final calibrated model is evaluated separately in the training notebook. Its classification and probability-calibration results are calculated during notebook execution.

Project Structure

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

Main Components

- app.py: Streamlit web interface for entering emails and displaying predictions.
- model/preprocess.py: Text preprocessing and input validation.
- model/predict.py: Loads the saved model, classifies emails, and returns prediction confidence.
- training/spam_detection.ipynb: Data exploration, similarity grouping, model comparison, calibration, evaluation, and model export.
- artifacts/spam_model.joblib: Saved calibrated model and metadata.
- tests/test_prediction.py: Automated tests for model loading, prediction, and input validation.

Installation

Requires Python 3.10 or newer, subject to the installed dependency versions.

git clone https://github.com/ann607361-coder/MailGuard-AI.git
cd MailGuard-AI

python -m venv .venv

# Windows
.venv\Scripts\activate

pip install -r requirements.txt

Run the Training Notebook

jupyter notebook training/spam_detection.ipynb

Run all cells from top to bottom.

The notebook performs data validation, exploration, similarity grouping, model comparison, calibration, evaluation, and final model training.

The trained model is saved to:

artifacts/spam_model.joblib

Run the Streamlit Application

Make sure the trained model exists in the "artifacts" folder.

streamlit run app.py

The application allows users to:

- Enter an email subject.
- Enter an email body.
- Classify the email as Spam or Ham.
- View prediction confidence.
- Receive validation messages for empty or invalid input.

The application loads the saved model and does not perform training.

Run Tests

python -m pytest tests/test_prediction.py -v

The automated tests cover:

- Model loading.
- Missing or invalid model files.
- Spam and Ham predictions.
- Prediction confidence.
- Shared text preprocessing.
- Empty and invalid inputs.
- Input length validation.
- Testing the saved model.

Project Work

This project was completed individually. All stages, including dataset preparation, preprocessing, model development, training, evaluation, testing, and Streamlit application development, were carried out independently.

Deployed Application

The application is deployed using Streamlit Community Cloud.

Deployment link: https://aimailguard-ai.streamlit.app/

Limitations

- The model is trained on the Enron-Spam dataset, which contains older business emails and spam messages.
- Performance may differ when classifying modern emails from other sources.
- The model is trained primarily on English emails and is not specifically trained for Arabic email classification.
- Only email subject and body text are used.
- Prediction confidence is a calibrated probability estimate, not a guarantee that an email is safe or spam.

Requirements Checklist

Requirement| Location
Dataset loading and validation| "training/spam_detection.ipynb"
Exploratory data analysis| Training notebook
Similarity grouping| Training notebook
Grouped data splitting| Training notebook
TF-IDF feature extraction| Training notebook
Model comparison| Training notebook
Probability calibration| Training notebook
Threshold selection| Training notebook
Model evaluation and confusion matrix| Training notebook
Model export using Joblib| Training notebook
Streamlit application| "app.py"
Model loading and prediction| "model/predict.py"
Shared preprocessing and validation| "model/preprocess.py"
Automated tests| "tests/test_prediction.py"
Project documentation and dependencies| "README.md", "CONTRIBUTIONS.md", "requirements.txt"
