"""Rapport HTML autonome, alimenté par les métriques calculées."""

import os
import subprocess
from datetime import UTC, datetime
from html import escape
from pathlib import Path
from string import Template

from src.config import PARAMS, SEED


def revision() -> str:
    """Lire le commit Actions ou le commit local, y compris hors dépôt."""
    if sha := os.getenv("GITHUB_SHA"):
        return sha[:8]
    try:
        return subprocess.check_output(
            ["git", "rev-parse", "--short=8", "HEAD"],
            cwd=Path(__file__).parent,
            stderr=subprocess.DEVNULL,
            text=True,
        ).strip()
    except (OSError, subprocess.CalledProcessError):
        return "hors Git"


def pct(ratio: float) -> str:
    """Formater une proportion en français."""
    return f"{ratio:.1%}".replace(".", ",").replace("%", " %")


def render(stats: dict, scores: dict) -> str:
    """Générer la vue HTML à partir des profils et des scores de validation."""
    groups = stats["profiles"]
    total = sum(g["size"] for g in groups)
    alive = sum(g["sum"] for g in groups)
    bars = []
    for k in (1, 2, 3):
        part = [g for g in groups if g["Pclass"] == k]
        count = sum(g["size"] for g in part)
        ratio = sum(g["sum"] for g in part) / count
        label = "1ʳᵉ" if k == 1 else f"{k}ᵉ"
        bars.append(
            f'<div class="bar"><span>{label} classe · {count}</span><div><i style="width:{ratio:.2%}"></i></div><b>{pct(ratio)}</b></div>'
        )
    (tn, fp), (fn, tp) = scores["matrix"]
    missing = (
        ", ".join(f"{escape(key)} ({value})" for key, value in stats["missing"].items()) or "aucune"
    )
    return Template(Path(__file__).with_name("report.html").read_text(encoding="utf-8")).substitute(
        date=datetime.now(UTC).strftime("%d/%m/%Y · %H:%M UTC"),
        sha=escape(revision()),
        bars="".join(bars),
        total=total,
        alive=alive,
        missing=missing,
        tn=tn,
        fp=fp,
        fn=fn,
        tp=tp,
        correct=tn + tp,
        positive=fn + tp,
        train=scores["train"],
        valid=scores["validation"],
        accuracy=pct(scores["accuracy"]),
        baseline=pct(scores["baseline"]),
        precision=pct(scores["precision"]),
        recall=pct(scores["recall"]),
        seed=SEED,
        **PARAMS,
    )
