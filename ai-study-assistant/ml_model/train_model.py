"""
train_model.py
Trains a simple ML intent-classification model for the AI Study Assistant.

Approach:
- Load intents.json (patterns -> tag)
- Vectorize patterns with TF-IDF
- Train a Logistic Regression classifier to predict the intent tag
- Save the trained vectorizer + model with joblib for use in chatbot_api.py

Run:
    pip install scikit-learn joblib
    python train_model.py
"""

import json
import joblib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.model_selection import train_test_split


def load_training_data(path="intents.json"):
    with open(path, "r") as f:
        data = json.load(f)

    texts, labels = [], []
    responses = {}

    for intent in data["intents"]:
        tag = intent["tag"]
        responses[tag] = intent["responses"]
        for pattern in intent["patterns"]:
            texts.append(pattern.lower())
            labels.append(tag)

    return texts, labels, responses


def train():
    texts, labels, responses = load_training_data()

    # Small dataset -> skip a held-out test split if too few samples per class
    try:
        X_train, X_test, y_train, y_test = train_test_split(
            texts, labels, test_size=0.2, random_state=42, stratify=labels
        )
    except ValueError:
        X_train, y_train = texts, labels
        X_test, y_test = texts, labels

    pipeline = Pipeline([
        ("tfidf", TfidfVectorizer(ngram_range=(1, 2))),
        ("clf", LogisticRegression(max_iter=1000)),
    ])

    pipeline.fit(X_train, y_train)

    accuracy = pipeline.score(X_test, y_test)
    print(f"Training complete. Accuracy on holdout set: {accuracy:.2f}")

    joblib.dump(pipeline, "study_assistant_model.pkl")
    joblib.dump(responses, "responses.pkl")
    print("Saved: study_assistant_model.pkl, responses.pkl")


if __name__ == "__main__":
    train()
