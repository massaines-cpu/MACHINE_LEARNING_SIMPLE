#api main.py

from fastapi import FastAPI
from pydantic import BaseModel
import joblib

app = FastAPI(title='API simple')

model = joblib.load('meilleur_modele.joblib')

class je_sais_pas(BaseModel):
    A: float
    B: float

@app.post('/predict')
def predict(data: je_sais_pas):
    X = data[[data.A, data.B]]
    Y = model.predict(X)
    return {"prediction": Y}
