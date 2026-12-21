import pandas as pd

from src.data_preprocessing import expand, summarize


def test_effectifs_et_survivants_par_classe() -> None:
    """Vérifier que le regroupement conserve les deux totaux dans chaque classe."""
    passengers = pd.DataFrame(
        [
            (1, 3, "male", 0, 0, 0),
            (2, 1, "female", 1, 0, 1),
            (3, 2, "male", 0, 1, 0),
            (4, 3, "male", 0, 0, 1),
            (5, 1, "female", 0, 2, 1),
            (6, 3, "female", 0, 0, 0),
        ],
        columns=["PassengerId", "Pclass", "Sex", "SibSp", "Parch", "Survived"],
    )

    features, survived = expand(summarize(passengers))
    before = passengers.groupby("Pclass")["Survived"].agg(["size", "sum"])
    after = survived.groupby(features["Pclass"]).agg(["size", "sum"])

    pd.testing.assert_frame_equal(before, after)
