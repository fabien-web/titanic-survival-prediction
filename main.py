"""Point d’entrée de la chaîne de prédiction Titanic."""

import json
from pathlib import Path

import pandas as pd

from src.config import MODELS, RAW, REPORTS, SUMMARY
from src.data_preprocessing import expand, load, prepare
from src.model_evaluation import evaluate
from src.model_training import fit, save
from src.report import render


def run(
    raw: Path = RAW, summary: Path = SUMMARY, reports: Path = REPORTS, models: Path = MODELS
) -> dict:
    """Évaluer, réentraîner puis produire le rapport et les prédictions disponibles."""
    stats, test = load(raw, summary)
    x, y = expand(stats)
    scores = evaluate(x, y)
    model = fit(x, y)
    save(model, models / "forest.joblib")
    if test is not None:
        pd.DataFrame(
            {"PassengerId": test.PassengerId, "Survived": model.predict(prepare(test))}
        ).to_csv(models / "submission.csv", index=False)
    reports.mkdir(parents=True, exist_ok=True)
    (reports / "index.html").write_text(render(stats, scores), encoding="utf-8")
    (reports / "metrics.json").write_text(json.dumps(scores, indent=2), encoding="utf-8")
    return scores


if __name__ == "__main__":
    print(run())
    print((REPORTS / "index.html").as_uri())
