import joblib

model = joblib.load("toxicity_model.pkl")
vectorizer = joblib.load("vectorizer.pkl")

def predict_toxicity(text):
    X = vectorizer.transform([text])
    pred = model.predict(X)[0]
    prob = max(model.predict_proba(X)[0])

    label = "toxic" if pred == 1 else "non-toxic"
    return label, prob
