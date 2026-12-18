"""Entraînement reproductible de la forêt aléatoire du tutoriel."""

from pathlib import Path

import joblib
import pandas as pd
from sklearn.ensemble import RandomForestClassifier

from src.config import PARAMS


def fit(x: pd.DataFrame, y: pd.Series) -> RandomForestClassifier:
    """Ajuster le classifieur sur les exemples fournis."""
    return RandomForestClassifier(**PARAMS).fit(x, y)


def save(model: RandomForestClassifier, path: Path) -> None:
    """Conserver le modèle réentraîné sur toutes les observations."""
    path.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(model, path)
