import pandas as pd
import matplotlib.pyplot as plt

# Lisibilité en impression monochrome.
plt.rcParams["axes.prop_cycle"] = plt.cycler(color=["0.15", "0.50", "0.30"])
plt.rcParams["boxplot.medianprops.color"] = "0.15"

# (1) Lecture du fichier et mise en place de l'index temporel
df = pd.read_csv("qualite_air_villes.csv")

df["date"] = pd.to_datetime(df["date"], format="%Y-%m-%d", errors="raise")
df = df.set_index("date").sort_index(kind="stable")

df.info()
print(df.head())

# (2) Statistiques descriptives de l'indice AQI par ville
stats_par_ville = df.groupby("ville")["indice_AQI"].describe()
print(stats_par_ville[["count", "mean", "std", "min", "50%", "max"]].round(3))

# (3a) Série temporelle de l'indice AQI pour une ville choisie
ville_ref = "VilleA"
df_ville = df[df["ville"] == ville_ref]

plt.figure(figsize=(6.4, 4.2))
plt.plot(df_ville.index, df_ville["indice_AQI"])
plt.xticks(df_ville.index[::15], df_ville.index[::15].strftime("%d/%m"))
plt.xlabel("Date (2024)")
plt.ylabel("Indicateur synthétique (sans unité)")
plt.title(f"Indicateur quotidien fictif pour {ville_ref}")
plt.tight_layout()
plt.show()

# (3b) Boîtes à moustaches comparant les distributions entre villes
plt.figure(figsize=(6.4, 4.2))
df.boxplot(
    column="indice_AQI", by="ville", ax=plt.gca(),
    color={"boxes": "0.15", "whiskers": "0.15",
           "medians": "0.15", "caps": "0.15"},
)
plt.ylabel("Indicateur synthétique (sans unité)")
plt.title("Distributions de l'indicateur fictif")
plt.suptitle("")  # suppression du titre superflu ajouté par boxplot
plt.tight_layout()
plt.show()

# (4) Moyennes mensuelles de l'indice AQI pour chaque ville
#     Regrouper par ville, puis calculer chaque moyenne mensuelle.
moyennes_mensuelles = (
    df.groupby("ville")["indice_AQI"]
      .resample(pd.offsets.MonthEnd(), closed="right", label="right")
      .mean()
      .unstack("ville")
)

print(moyennes_mensuelles)

# Visualisation des moyennes mensuelles par ville
plt.figure(figsize=(4.8, 3.6))
# Une combinaison de style et de marqueur propre à chaque ville.
styles = ["-", "--", ":"]
marqueurs = ["o", "s", "^"]
for ville, style, marqueur in zip(
    moyennes_mensuelles.columns, styles, marqueurs
):
    plt.plot(
        moyennes_mensuelles.index, moyennes_mensuelles[ville],
        linestyle=style, marker=marqueur, linewidth=2.0, label=ville,
    )
plt.xticks(
    moyennes_mensuelles.index,
    moyennes_mensuelles.index.strftime("%d/%m"),
)
plt.xlabel("Fin de mois (2024)")
plt.legend(loc="center left", bbox_to_anchor=(1.02, 0.5))
plt.ylabel("Indicateur moyen (sans unité)")
plt.title("Moyennes mensuelles par ville fictive")
plt.tight_layout()
plt.show()
