import json
from pathlib import Path

import joblib
import pandas as pd
import pytest

from main import run
from src.config import FEATURES, SUMMARY
from src.data_preprocessing import expand, load, prepare, summarize
from src.model_evaluation import evaluate
from src.model_training import fit


def sample() -> pd.DataFrame:
    """Construire trois passagers fictifs dont deux voyagent en famille."""
    return pd.DataFrame(
        {
            "PassengerId": [1, 2, 3],
            "Sex": ["male", "female", "male"],
            "Pclass": [3, 1, 2],
            "SibSp": [0, 1, 0],
            "Parch": [0, 0, 2],
            "Survived": [0, 1, 1],
            "Age": [None, 30, 44],
        }
    )


def test_preparation() -> None:
    """Vérifier le codage, les valeurs absentes et l’exclusion de la cible."""
    x = prepare(sample())
    assert list(x) == FEATURES
    assert x.values.tolist() == [[3, 0, 0], [1, 1, 1], [2, 0, 1]]
    assert not x.isna().any().any()
    assert summarize(sample())["missing"] == {"Age": 1}


@pytest.mark.parametrize(
    ("column", "value"),
    [
        ("Sex", "?"),
        ("SibSp", -1),
        ("Pclass", 4),
        ("Parch", None),
        ("PassengerId", 2),
        ("Survived", 3),
    ],
)
def test_bad_value(column: str, value: object) -> None:
    """Refuser les données incohérentes et les identifiants en double."""
    frame = sample()
    frame.loc[0, column] = value
    with pytest.raises(ValueError):
        summarize(frame)


def test_schema() -> None:
    """Signaler les colonnes indispensables manquantes."""
    with pytest.raises(ValueError, match="Parch"):
        prepare(sample().drop(columns="Parch"))


def test_official_counts(tmp_path: Path) -> None:
    """Réconcilier les totaux des profils avec le jeu d’apprentissage."""
    stats, test = load(tmp_path)
    assert test is None
    x, y = expand(stats)
    assert len(x) == 891 and y.sum() == 342 and len(x.drop_duplicates()) == 12
    assert not x.isna().any().any()
    assert set(y) == {0, 1}
    assert set(x.Family) == set(x.Female) == {0, 1}
    assert set(x.Pclass) == {1, 2, 3}
    assert set(x.columns) == set(FEATURES)


def test_invalid_profile() -> None:
    """Refuser davantage de survivants que de passagers."""
    with pytest.raises(ValueError):
        expand({"profiles": [{"size": 3, "sum": 4, "Pclass": 1, "Female": 0, "Family": 0}]})


def test_training() -> None:
    """Vérifier le schéma du modèle et la reproductibilité du score."""
    x, y = expand(json.loads(SUMMARY.read_text()))
    model = fit(x, y)
    assert model.feature_names_in_.tolist() == FEATURES
    assert set(model.predict(x)) == {0, 1}
    scores = evaluate(x, y)
    assert scores == evaluate(x, y)
    (tn, fp), (fn, tp) = scores["matrix"]
    assert tn + fp + fn + tp == scores["validation"] == 179
    assert scores["accuracy"] == pytest.approx((tn + tp) / 179)
    assert scores["recall"] == pytest.approx(tp / (tp + fn))
    assert scores["accuracy"] > scores["baseline"]


def test_clone(tmp_path: Path) -> None:
    """Exécuter le parcours public sans CSV dans un répertoire isolé."""
    reports, models = tmp_path / "site", tmp_path / "models"
    scores = run(tmp_path, SUMMARY, reports, models)
    assert json.loads((reports / "metrics.json").read_text()) == scores
    html = (reports / "index.html").read_text(encoding="utf-8")
    assert "Matrice de confusion" in html and "891" in html and "$" not in html
    assert {p.name for p in reports.iterdir()} == {"index.html", "metrics.json"}
    assert joblib.load(models / "forest.joblib").n_features_in_ == 3


def test_local(tmp_path: Path) -> None:
    """Tester les prédictions locales sur des CSV fictifs et une paire incomplète."""
    frame = pd.concat([sample()] * 20, ignore_index=True)
    frame["PassengerId"] = range(len(frame))
    frame.to_csv(tmp_path / "train.csv", index=False)
    with pytest.raises(FileNotFoundError):
        load(tmp_path)
    sample().drop(columns="Survived").to_csv(tmp_path / "test.csv", index=False)
    run(tmp_path, SUMMARY, tmp_path / "site", tmp_path / "models")
    pred = pd.read_csv(tmp_path / "models" / "submission.csv")
    assert pred.PassengerId.tolist() == [1, 2, 3]
    assert set(pred.Survived) <= {0, 1}
