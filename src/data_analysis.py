"""Comparer les taux de survie à partir des profils du Titanic."""

import pandas as pd

from src.data_preprocessing import load


def survival_by(profiles: pd.DataFrame, column: str) -> pd.DataFrame:
    """Calculer le taux sur tous les passagers de chaque catégorie représentée."""
    totals = profiles.groupby(column, observed=True).agg(
        effectif=("size", "sum"),
        survivants=("sum", "sum"),
    )
    totals = totals.loc[totals["effectif"] > 0].copy()
    totals["taux"] = totals["survivants"] / totals["effectif"]
    return totals


def main() -> None:
    """Afficher les résultats par sexe, classe et présence familiale."""
    stats, _ = load()
    profiles = pd.DataFrame(stats["profiles"])
    groups = {
        "Female": ("Sexe", {0: "Hommes", 1: "Femmes"}),
        "Pclass": ("Classe", {1: "1re", 2: "2e", 3: "3e"}),
        "Family": ("Famille à bord", {0: "Sans proche", 1: "Avec proche"}),
    }
    for column, (title, labels) in groups.items():
        table = survival_by(profiles, column).rename(index=labels)
        print(table.rename_axis(title).to_string(formatters={"taux": "{:.1%}".format}))
        print()


if __name__ == "__main__":
    main()
