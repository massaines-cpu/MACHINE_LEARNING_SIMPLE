#test.py
import requests
import csv

url = 'http://127.0.0.1:8000/predict'
url2 = 'http://127.0.0.1:8000/classe'

data = {"A": 13, "B": 20}

reponse = requests.post(url, json=data)
prediction = reponse.json()["prediction"]

with open('prediction_Y.csv', 'w') as file:
    writer = csv.writer(file)
    writer.writerow(['A', 'B', 'Y'])
    writer.writerow([data['A'], data['B'], prediction])

