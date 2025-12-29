import pandas as pd
import joblib

from src.models.toxicity_model import build_model
from src.data.preprocess import clean_text
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

def train():
    data = pd.read_csv("data/processed/labeled_data.csv")

    data["text"] = data["text"].apply(clean_text)

    X = data["text"]
    y = data["label"]

    vectorizer, model = build_model()
    X_vec = vectorizer.fit_transform(X)

    X_train, X_test, y_train, y_test = train_test_split(
        X_vec, y, test_size=0.2, random_state=42
    )

    model.fit(X_train, y_train)

    preds = model.predict(X_test)
    acc = accuracy_score(y_test, preds)

    joblib.dump(model, "toxicity_model.pkl")
    joblib.dump(vectorizer, "vectorizer.pkl")

    print("✅ Training complete")
    print(f"Accuracy: {acc:.2f}")

if __name__ == "__main__":
    train()
