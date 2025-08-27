import pandas as pd
import matplotlib.pyplot as plt

# Charger le dataset final
df = pd.read_csv("data/final_dataset.csv")

# Compter le nombre de tweets par classe
counts = df['Class'].value_counts()  # 0 = Non abusif, 1 = Abusif

# Afficher le résultat
print(counts)

# Visualisation simple avec un bar chart
plt.figure(figsize=(6,4))
counts.plot(kind='bar', color=['skyblue', 'salmon'])
plt.xticks(ticks=[0,1], labels=['Non abusif', 'Abusif'], rotation=0)
plt.ylabel("Nombre de tweets")
plt.title("Répartition des classes")
plt.show()
plt.savefig("data/class_distribution.png")
print("✅ Graphique sauvegardé : data/class_distribution.png")