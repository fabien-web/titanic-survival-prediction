"""Paramètres communs au modèle et aux fichiers produits."""

from pathlib import Path

ROOT = Path(__file__).resolve().parent
RAW = ROOT / "titanic"
SUMMARY = ROOT / "data" / "profils.json"
REPORTS = ROOT / "reports"
MODELS = ROOT / "models"
FEATURES = ["Pclass", "Female", "Family"]
PARAMS = {"n_estimators": 100, "max_depth": 5, "random_state": 1}
VALIDATION_SIZE = 0.2
SEED = 42
