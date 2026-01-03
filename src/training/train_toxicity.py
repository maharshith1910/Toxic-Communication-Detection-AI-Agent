import pandas as pd
import joblib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

def train():
    data = pd.read_csv("data/processed/labeled_data.csv")

    X = data["text"]
    y = data["label"]

    vectorizer = TfidfVectorizer(stop_words="english", max_features=5000)
    X_vec = vectorizer.fit_transform(X)

    model = LogisticRegression(max_iter=1000)
    model.fit(X_vec, y)

    joblib.dump(model, "toxicity_model.pkl")
    joblib.dump(vectorizer, "vectorizer.pkl")

    print("✅ Model trained & saved")

if __name__ == "__main__":
    train()
