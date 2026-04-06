from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import numpy as np

app = FastAPI()

model = joblib.load("backend/spam_model.pkl")
tfidf = joblib.load("backend/tfidf.pkl")

class Email(BaseModel):
    message: str


SPAM_WORDS = ["click", "claim", "win", "free", "offer", "prize", "urgent"]


@app.post("/predict")
def predict(email: Email):
    text = email.message.lower()

    vec = tfidf.transform([text])

    prediction = model.predict(vec)[0]

    if hasattr(model, "predict_proba"):
        proba = model.predict_proba(vec)[0]
        confidence = max(proba) * 100
    else:
        confidence = 50.0  

    found_keywords = [word for word in SPAM_WORDS if word in text]

    return {
        "spam": bool(prediction),
        "confidence": float(round(confidence, 2)),
        "keywords": found_keywords
    }