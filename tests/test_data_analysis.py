import pandas as pd

from src.data_analysis import survival_by


def test_taux_pondere() -> None:
    """Compter les dix passagers même si les deux profils ont des tailles différentes."""
    profiles = pd.DataFrame(
        {
            "Pclass": [1, 1],
            "Family": [0, 1],
            "size": [2, 8],
            "sum": [1, 1],
        }
    )

    family = survival_by(profiles, "Family")
    assert family.loc[0, "taux"] == 1 / 2
    assert family.loc[1, "taux"] == 1 / 8

    classes = survival_by(profiles, "Pclass")
    assert classes.loc[1, "effectif"] == 10
    assert classes.loc[1, "survivants"] == 2
    assert classes.loc[1, "taux"] == 0.2


def test_classe_absente() -> None:
    """Distinguer une classe absente d'une classe où personne n'a survécu."""
    profiles = pd.DataFrame(
        {
            "Pclass": pd.Categorical([1, 3], categories=[1, 2, 3]),
            "size": [4, 2],
            "sum": [3, 0],
        }
    )

    classes = survival_by(profiles, "Pclass")
    assert list(classes.index) == [1, 3]
    assert classes.loc[3, "taux"] == 0
