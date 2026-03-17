#api main.py

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title='API simple')

class je_sais_pas(BaseModel):
    A = int
    B = int
    Y = int

@app.post('/predict')