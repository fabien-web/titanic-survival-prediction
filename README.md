# Titanic · Prédire la survie à bord

[Rapport GitHub Pages](https://fabien-web.github.io/titanic-survival-prediction/) (après le premier déploiement) · [Kanban](https://github.com/users/fabien-web/projects/2) · [Actions](https://github.com/fabien-web/titanic-survival-prediction/actions) · [Architecture](docs/architecture.md) · [Démonstration](docs/demo.md)

Ce projet de BUT Science des données transforme le [Titanic Tutorial d’Alexis Cook](https://www.kaggle.com/code/alexisbcook/titanic-tutorial) en une chaîne Python testable. Elle compare une forêt aléatoire à une règle simple, mesure ses erreurs puis publie un rapport statique après validation humaine.

## Reproduire le résultat

Avec [uv](https://docs.astral.sh/uv/getting-started/installation/) et Git, depuis un terminal dans le clone du dépôt, exécuter les deux commandes suivantes. uv prépare Python 3.13 et l’environnement local.

```sh
uv sync
uv run python main.py
```

Ouvrir `reports/index.html`. Le script enregistre aussi les métriques dans `reports/metrics.json` et le modèle final dans `models/forest.joblib`. Aucun service web ni compte Kaggle ne sont nécessaires pour ce parcours.

## Comprendre le résultat

Sur 891 exemples annotés, 712 servent à l’entraînement initial et 179 à la validation stratifiée. La forêt d’origine (100 arbres, profondeur 5, graine 1) atteint **144/179, soit 80,4 %** contre **110/179, soit 61,5 %** en prédisant toujours la classe majoritaire. Elle reconnaît 37 survivants sur 69. La forte précision des prédictions de survie (92,5 %) coexiste avec un rappel de 53,6 %. Ces mesures dépendent de la partition utilisée et ne représentent pas un score de compétition.

La classe du billet et le sexe sont conservés. Les deux décomptes de proches du tutoriel deviennent un indicateur de présence familiale. Cette simplification perd la taille de la famille et rend possible une reproduction à partir de douze groupes. Voir les [choix et limites](docs/architecture.md).

## Données

- Le clone contient les **effectifs agrégés** issus de [Titanic sur Kaggle](https://www.kaggle.com/competitions/titanic/data) dans `data/profils.json`. Chaque groupe comporte un effectif et un nombre de survivants. Les noms, billets et identifiants individuels sont absents.
- Pour refaire le calcul depuis les données individuelles, obtenir les deux CSV conformément au [règlement](https://www.kaggle.com/competitions/titanic/rules), les placer dans `data/train.csv` et `data/test.csv` puis relancer la même commande. Le programme reconstitue les statistiques et écrit aussi les 418 prédictions dans `models/submission.csv`. Le fichier d’exemple gender_submission.csv ne fournit pas la vérité terrain.
- Le notebook original sous licence [Apache 2.0](notebooks/LICENSE.txt) se trouve dans [notebooks/](notebooks/titanic-tutorial.ipynb). Ses chemins ciblent Kaggle. Le point d’entrée local est `main.py`.

## Contrôles qualité

```sh
uv run ruff check
uv run ruff format --check
uv run pytest -q
```

Pour appliquer le formatage, utiliser `uv run ruff format`. Les contrôles portent sur le code Python refactorisé. Le notebook source est conservé tel quel.

## Contributions de l’équipe

Dans chaque pull request (PR), **Files changed** montre les lignes modifiées, **Commits** indique les auteurs et **Conversation** conserve les revues. Les liens de recherche incluent aussi les PR fermées. Une tâche prévue apparaît dans les issues avant que son auteur ouvre sa PR.

| Membre | Travail et rôle proposé | Modifications |
|---|---|---|
| Fabien Thibout | Code Master, intégration Python, tests et CI/CD | [PR #7](https://github.com/fabien-web/titanic-survival-prediction/pull/7/files) · [Toutes ses PR](https://github.com/fabien-web/titanic-survival-prediction/pulls?q=is%3Apr+author%3Afabien-web) |
| Yusuf Aslan | Data Master, contrôle des profils et reproduction du score [#6](https://github.com/fabien-web/titanic-survival-prediction/issues/6) | [PR de Yusuf](https://github.com/fabien-web/titanic-survival-prediction/pulls?q=is%3Apr+author%3AYusufAslan01) |
| Manceh Heniche | Évaluation, vérification de la précision et interprétation [#8](https://github.com/fabien-web/titanic-survival-prediction/issues/8) | [PR de la branche prévue](https://github.com/fabien-web/titanic-survival-prediction/pulls?q=is%3Apr+head%3Afeature%2Fprecision-manceh) |

[Historique de main](https://github.com/fabien-web/titanic-survival-prediction/commits/main/) · [Contributions après fusion](https://github.com/fabien-web/titanic-survival-prediction/graphs/contributors) · [Guide pour ouvrir une PR](docs/demo.md#contribuer)

Chaque membre travaille avec son compte sur une branche `feature/...` et associe sa PR à une issue avec `Closes #numéro`. Un autre membre relit le changement. Une revue, la résolution des conversations et la réussite du contrôle **Qualité Python** sont obligatoires avant fusion dans `main`.

Le [workflow](.github/workflows/ci.yml) teste les PR et les push sur main. Seule main construit le rapport pour Pages. Le déploiement attend l’approbation de l’environnement `production`. Seul le contenu de `reports/` est publié.
