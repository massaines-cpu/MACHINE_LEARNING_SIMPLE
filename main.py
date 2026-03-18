#api main.py

from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import numpy as np

app = FastAPI(title='API simple')

model = joblib.load('meilleur_modele.joblib')
groupe_cluster = joblib.load('kmeans_clustering.joblib')

class Valeurs(BaseModel):
    A: float
    B: float

@app.post('/predict')
def predict(data: Valeurs):
    X = np.array([[data.A, data.B]])
    Y = model.predict(X)
    return {'prediction': float(Y[0])}

#Ajouter une route `/classe` à l’API qui détermine la classe de (ABY) en fonction de A, B et Y.
@app.post('/classe')
def classe_groupe(data: Valeurs):
    X = np.array([[data.A, data.B]])
    Y = model.predict(X)
    classe = groupe_cluster.predict([['A', 'B']])

    return {
        'A': data.A,
        'B': data.B,
        'Y': float(Y[0]),
        'classe': int(classe[0])}

