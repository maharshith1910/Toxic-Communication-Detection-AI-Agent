import joblib
from src.data.preprocess import clean_text

model = joblib.load("toxicity_model.pkl")
vectorizer = joblib.load("vectorizer.pkl")

def predict_toxicity(text: str) -> float:
    cleaned = clean_text(text)
    vec = vectorizer.transform([cleaned])
    prob = model.predict_proba(vec)[0][1]
    return round(prob, 2)

if __name__ == "__main__":
    msg = "You always mess things up"
    score = predict_toxicity(msg)
    print(f"Toxicity Score: {score}")
