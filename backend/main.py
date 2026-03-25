from fastapi import FastAPI
from pydantic import BaseModel
import joblib

app = FastAPI()

model = joblib.load("backend/spam_model.pkl")
tfidf = joblib.load("backend/tfidf.pkl")

class Email(BaseModel):
    message: str

@app.post("/predict")
def predict(email: Email):
    vec = tfidf.transform([email.message])
    res = model.predict(vec)[0]
    return {"spam": bool(res)}
