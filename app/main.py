from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import numpy as np
import os

MODEL_PATH = os.path.join("model", "model.pkl")

app = FastAPI(title="Iris Classifier - MLOps in Action")

class Features(BaseModel):
    sepal_length: float
    sepal_width: float
    petal_length: float
    petal_width: float

@app.get("/")
def root():
    return {"message": "ML Model is up and running!"}

@app.get("/health")
def health():
    # Simple health endpoint for the mini-challenge and readiness checks
    return {"status": "ok"}

def load_model():
    if os.path.exists(MODEL_PATH):
        return joblib.load(MODEL_PATH)
    else:
        return None

MODEL = load_model()

@app.post("/predict")
def predict(features: Features):
    global MODEL
    if MODEL is None:
        return {"error": "Model not found. Train the model first by running the notebook."}
    x = np.array([[features.sepal_length, features.sepal_width, features.petal_length, features.petal_width]])
    pred = MODEL.predict(x)[0]
    return {"predicted_class": int(pred)}
