"""Lecture des CSV privés et transformation en effectifs par profil."""

import json
from pathlib import Path

import pandas as pd

from src.config import FEATURES, RAW, SUMMARY


def prepare(frame: pd.DataFrame) -> pd.DataFrame:
    """Vérifier les variables utiles et coder la présence de proches."""
    required = {"Pclass", "Sex", "SibSp", "Parch", "PassengerId"}
    if missing := required.difference(frame.columns):
        raise ValueError(f"Colonnes absentes : {sorted(missing)}")
    if frame[list(required)].isna().any().any() or frame.PassengerId.duplicated().any():
        raise ValueError("Identifiant dupliqué ou donnée utile manquante")
    if not frame.Sex.isin(["female", "male"]).all() or not frame.Pclass.isin([1, 2, 3]).all():
        raise ValueError("Sexe ou classe non reconnu")
    counts = frame[["SibSp", "Parch"]]
    if not counts.ge(0).all().all() or (counts % 1 != 0).any().any():
        raise ValueError("Nombre de proches invalide")
    return pd.DataFrame(
        {
            "Pclass": frame.Pclass,
            "Female": frame.Sex.eq("female").astype(int),
            "Family": counts.sum(axis=1).gt(0).astype(int),
        }
    )


def summarize(train: pd.DataFrame) -> dict:
    """Calculer des statistiques de groupes sans conserver de données nominatives."""
    x = prepare(train)
    if "Survived" not in train or not train.Survived.isin([0, 1]).all():
        raise ValueError("Cible Survived absente ou invalide")
    groups = (
        x.assign(Survived=train.Survived)
        .groupby(FEATURES)
        .Survived.agg(["size", "sum"])
        .reset_index()
    )
    return {
        "profiles": groups.to_dict("records"),
        "missing": train.isna().sum().loc[lambda n: n > 0].to_dict(),
    }


def expand(stats: dict) -> tuple[pd.DataFrame, pd.Series]:
    """Pondérer les profils par leurs effectifs pour le bootstrap de la forêt."""
    rows = []
    for group in stats["profiles"]:
        n, alive = group["size"], group["sum"]
        values = [group[k] for k in FEATURES]
        if not (
            isinstance(n, int)
            and isinstance(alive, int)
            and 0 <= alive <= n
            and n > 0
            and values[0] in (1, 2, 3)
            and set(values[1:]) <= {0, 1}
        ):
            raise ValueError("Profil invalide")
        rows.extend([values + [0]] * (n - alive))
        rows.extend([values + [1]] * alive)
    table = pd.DataFrame(rows, columns=[*FEATURES, "Survived"])
    return table[FEATURES], table.Survived


def load(raw: Path = RAW, summary: Path = SUMMARY) -> tuple[dict, pd.DataFrame | None]:
    """Préférer la paire de CSV locale et sinon lire les statistiques versionnées."""
    train, test = raw / "train.csv", raw / "test.csv"
    if train.exists() or test.exists():
        if not (train.is_file() and test.is_file()):
            raise FileNotFoundError(
                "Les deux CSV train.csv et test.csv sont nécessaires dans data/"
            )
        stats = summarize(pd.read_csv(train))
        holdout = pd.read_csv(test)
        prepare(holdout)
        return stats, holdout
    return json.loads(summary.read_text(encoding="utf-8")), None
