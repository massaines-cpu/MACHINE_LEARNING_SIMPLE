#api main.py

from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import numpy as np

app = FastAPI(title='API simple')

model = joblib.load('meilleur_modele.joblib')

class Valeurs(BaseModel):
    A: float
    B: float

@app.post('/predict')
def predict(data: Valeurs):
    X = np.array([[data.A, data.B]])
    Y = model.predict(X)
    return {'prediction': float(Y[0])}
