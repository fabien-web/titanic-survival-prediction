"""Mesure des performances sur une partition indépendante."""

import pandas as pd
from sklearn.metrics import accuracy_score, confusion_matrix, precision_score, recall_score
from sklearn.model_selection import train_test_split

from src.config import SEED, VALIDATION_SIZE
from src.model_training import fit


def evaluate(x: pd.DataFrame, y: pd.Series) -> dict:
    """Comparer le modèle au vote majoritaire sans utiliser le test Kaggle."""
    xt, xv, yt, yv = train_test_split(
        x, y, test_size=VALIDATION_SIZE, stratify=y, random_state=SEED
    )
    pred = fit(xt, yt).predict(xv)
    return {
        "train": len(yt),
        "validation": len(yv),
        "accuracy": accuracy_score(yv, pred),
        "baseline": accuracy_score(yv, [yt.mode().iloc[0]] * len(yv)),
        "recall": recall_score(yv, pred, zero_division=0),
        "precision": precision_score(yv, pred, zero_division=0),
        "matrix": confusion_matrix(yv, pred, labels=[0, 1]).tolist(),
    }
