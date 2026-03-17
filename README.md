Consignes

1. Observer les données
2. Analyser les données (corrélations, etc.)
3. Répondre à ces questions :
   - Est-ce qu’on peut prédire B en fonction de A ?
   - Est-ce qu’on peut prédire Y en fonction de B ?
   - Est-ce qu’on peut prédire Y en fonction de A et B ?
4. Proposer des modèles de prédiction de Y (comparer les différents modèles, leurs scores etc.)
5. Choisir le meilleur modèle et le sauver.
6. Créer une API avec une route `/predict` qui prend A et B en entrée et retourne une prédiction de Y.
7. Faire un script de test (`test.py`) qui envoie différentes valeurs de A et B à l’API et enregistre A, B et le Y prédit dans un csv.
8. Faire du clustering sur A et B pour retrouver les 3 classes de (A, B).
9. Ajouter une route `/classe` à l’API qui détermine la classe de (ABY) en fonction de A, B et Y.
10. Ajouter des tests à `test.py` pour tester la route `/classe`. Enregistrer les résultats dans une colonne `classe` du csv généré.