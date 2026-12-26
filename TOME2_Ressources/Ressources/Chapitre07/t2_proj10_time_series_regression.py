"""
Projet 10 : Prédiction sur une série temporelle simple.

Ce script :
    - charge 'serie_temperature_synthetique.csv' ;
    - construit un problème de régression supervisée en utilisant
      des valeurs retardées (T_{t-1}, T_{t-7}) comme variables explicatives ;
    - réalise un découpage apprentissage/test en respectant l'ordre temporel ;
    - ajuste deux modèles de régression :
          * Régression linéaire ;
          * Arbre de décision.
    - évalue les modèles (RMSE, R^2) ;
    - trace la série complète et les prédictions sur la période de test.
"""


import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.metrics import mean_squared_error, r2_score
from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeRegressor


def charger_serie(chemin: str) -> pd.DataFrame:
    """Charge, contrôle et ordonne la série chronologiquement."""
    df = pd.read_csv(chemin)
    colonnes_attendues = {"date", "temperature_C"}
    manquantes = colonnes_attendues - set(df.columns)
    if manquantes:
        raise ValueError(f"Colonnes manquantes : {sorted(manquantes)}")

    df["date"] = pd.to_datetime(df["date"], errors="raise")
    df["temperature_C"] = pd.to_numeric(df["temperature_C"], errors="raise")
    if df["date"].isna().any() or not np.isfinite(df["temperature_C"]).all():
        raise ValueError("Dates manquantes ou températures non finies.")
    df = df.sort_values("date").reset_index(drop=True)
    if df["date"].duplicated().any():
        raise ValueError("La série contient des dates dupliquées.")
    if not df["date"].diff().iloc[1:].eq(pd.Timedelta(days=1)).all():
        raise ValueError(
            "Une observation par jour, sans jour manquant, est requise."
        )
    return df


def construire_variables_retard(df: pd.DataFrame) -> pd.DataFrame:
    """
    Ajoute des variables explicatives basées sur des retards de la température :
        - temp_lag1 : température à J-1 ;
        - temp_lag7 : température à J-7.
    Les premières lignes (avec NaN) sont supprimées.
    """
    df = df.copy()
    df["temp_lag1"] = df["temperature_C"].shift(1)
    df["temp_lag7"] = df["temperature_C"].shift(7)
    df = df.dropna(
        subset=["temperature_C", "temp_lag1", "temp_lag7"]
    ).reset_index(drop=True)
    return df


def split_train_test(
    df: pd.DataFrame,
    frac_train: float = 0.8,
) -> tuple[pd.DataFrame, pd.DataFrame]:
    """
    Découpage apprentissage / test en respectant l'ordre temporel.
    La fraction 'frac_train' des premières lignes forme l'apprentissage.
    """
    if not 0.0 < frac_train < 1.0:
        raise ValueError("frac_train doit appartenir à l'intervalle ]0, 1[.")

    n = len(df)
    n_train = int(frac_train * n)
    if n_train < 2 or n - n_train < 2:
        raise ValueError(
            "Il faut au moins deux lignes par ensemble pour l'évaluation."
        )
    df_train = df.iloc[:n_train].copy()
    df_test = df.iloc[n_train:].copy()
    return df_train, df_test


def entrainer_modeles(
    df_train: pd.DataFrame,
    df_test: pd.DataFrame,
) -> None:
    """Entraîne les modèles et affiche les performances + graphiques."""
    X_train = df_train[["temp_lag1", "temp_lag7"]].values
    y_train = df_train["temperature_C"].values

    X_test = df_test[["temp_lag1", "temp_lag7"]].values
    y_test = df_test["temperature_C"].values
    if y_test.min() == y_test.max():
        raise ValueError("R^2 est indéfini pour une cible de test constante.")

    # -----------------------------------------------------------------
    # 0) Baseline naïve : persistance T_t ~= T_{t-1}
    # -----------------------------------------------------------------
    y_pred_naif = X_test[:, 0]
    rmse_naif = np.sqrt(mean_squared_error(y_test, y_pred_naif))
    r2_naif = r2_score(y_test, y_pred_naif)

    # -----------------------------------------------------------------
    # 1) Régression linéaire
    # -----------------------------------------------------------------
    reg_lin = LinearRegression()
    reg_lin.fit(X_train, y_train)

    y_pred_lin = reg_lin.predict(X_test)

    rmse_lin = np.sqrt(mean_squared_error(y_test, y_pred_lin))
    r2_lin = r2_score(y_test, y_pred_lin)

    # -----------------------------------------------------------------
    # 2) Arbre de décision
    # -----------------------------------------------------------------
    reg_tree = DecisionTreeRegressor(max_depth=5, random_state=0)
    reg_tree.fit(X_train, y_train)

    y_pred_tree = reg_tree.predict(X_test)

    rmse_tree = np.sqrt(mean_squared_error(y_test, y_pred_tree))
    r2_tree = r2_score(y_test, y_pred_tree)

    # Affichage des performances
    print("=== Performances sur l'ensemble de test ===")
    print(f"Persistance J-1     : RMSE = {rmse_naif:.3f}, R^2 = {r2_naif:.3f}")
    print(f"Régression linéaire : RMSE = {rmse_lin:.3f}, R^2 = {r2_lin:.3f}")
    print(f"Arbre de décision   : RMSE = {rmse_tree:.3f}, R^2 = {r2_tree:.3f}")
    print()

    # -----------------------------------------------------------------
    # Figures (styles NB lisibles)
    # -----------------------------------------------------------------
    # (a) Série temporelle complète
    fig1, ax1 = plt.subplots(figsize=(8, 4))
    ax1.plot(
        df_train["date"],
        df_train["temperature_C"],
        linestyle="-",
        linewidth=1.0,
        label="apprentissage",
    )
    ax1.plot(
        df_test["date"],
        df_test["temperature_C"],
        linestyle="--",
        linewidth=1.0,
        label="test",
    )
    ax1.set_xlabel("Date", fontweight="bold")
    ax1.set_ylabel("Température [°C]", fontweight="bold")
    ax1.set_title("Série temporelle synthétique", fontweight="bold")
    ax1.grid(True)
    leg1 = ax1.legend(
        loc="upper center", bbox_to_anchor=(0.5, -0.23), ncol=2
    )
    if leg1 is not None:
        for txt in leg1.get_texts():
            txt.set_fontweight("bold")
    plt.tight_layout()
    plt.savefig("t2_proj10_serie_complete.png", dpi=300, bbox_inches="tight")
    plt.show()

    # (b) Prédictions sur la période de test
    fig2, ax2 = plt.subplots(figsize=(8, 4))
    dates_test = df_test["date"].values

    ax2.plot(
        dates_test,
        y_test,
        linestyle="-",
        linewidth=1.2,
        marker="o",
        markersize=3.0,
        label="observations",
    )
    ax2.plot(
        dates_test,
        y_pred_naif,
        linestyle=":",
        linewidth=1.0,
        label="persistance J-1",
    )
    ax2.plot(
        dates_test,
        y_pred_lin,
        linestyle="--",
        linewidth=1.1,
        marker="s",
        markersize=3.0,
        label="préd. régression linéaire",
    )
    ax2.plot(
        dates_test,
        y_pred_tree,
        linestyle="-.",
        linewidth=1.1,
        marker="^",
        markersize=3.0,
        label="préd. arbre de décision",
    )

    ax2.set_xlabel("Date", fontweight="bold")
    ax2.set_ylabel("Température [°C]", fontweight="bold")
    ax2.set_title("Prédictions sur la période de test", fontweight="bold")
    ax2.grid(True)
    leg2 = ax2.legend()
    if leg2 is not None:
        for txt in leg2.get_texts():
            txt.set_fontweight("bold")
    plt.tight_layout()
    plt.savefig("t2_proj10_predictions_test.png", dpi=300, bbox_inches="tight")
    plt.show()


def main() -> None:
    plt.style.use("grayscale")
    plt.rcParams.update({"font.size": 12})
    chemin = "serie_temperature_synthetique.csv"
    df = charger_serie(chemin)

    # Construction des variables retardées
    df_feat = construire_variables_retard(df)

    # Découpage apprentissage / test
    df_train, df_test = split_train_test(df_feat, frac_train=0.8)

    # Entraînement et évaluation des modèles
    entrainer_modeles(df_train, df_test)


if __name__ == "__main__":
    main()
