import pandas as pd

tableau = pd.read_csv("donnees_perceptron.csv")
print(tableau.head())
print("Effectifs :", tableau["classe"].value_counts().sort_index().to_dict())
