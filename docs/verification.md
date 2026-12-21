# Vérification des profils du Titanic

Depuis la racine du dépôt, avec les 12 profils de `data/profils.json` :

```bash
uv sync --locked
uv run python -m src.data_analysis
uv run pytest -q
uv run ruff check
uv run ruff format --check
uv run python main.py
```

## Le regroupement conserve-t-il les effectifs par classe ?

Sur les six passagers fictifs du test, on compte deux survivants en première,
aucun en deuxième et un en troisième. Après `summarize` puis `expand`, on retrouve
les mêmes effectifs et les mêmes nombres de survivants dans chaque classe.
Si on déplaçait un survivant de première en deuxième en échangeant deux résultats,
on aurait toujours trois survivants sur six. Le contrôle par classe repère cet écart.

## Résultats sur les données du projet

Chaque regroupement donne **891 passagers et 342 survivants**, soit 38,4 %.
Les trois tableaux décrivent les mêmes passagers sous des angles différents.

| Groupe | Passagers | Survivants | Taux de survie |
|---|---:|---:|---:|
| Femmes | 314 | 233 | 74,2 % |
| Hommes | 577 | 109 | 18,9 % |
| Première classe | 216 | 136 | 63,0 % |
| Deuxième classe | 184 | 87 | 47,3 % |
| Troisième classe | 491 | 119 | 24,2 % |
| Avec au moins un proche | 354 | 179 | 50,6 % |
| Sans proche déclaré | 537 | 163 | 30,4 % |

Pour calculer un taux, on additionne les survivants et on divise par l'effectif total.
Avec 1 survivant sur 2 et 1 sur 8, on obtient 2 sur 10, soit 20 %.
La moyenne des deux pourcentages donnerait 31,25 % car les deux profils auraient
le même poids. On omet les catégories sans passager. Un taux de 0 % signifie
qu'il y avait des passagers et qu'aucun n'a survécu.

## Comment lire les écarts ?

Le taux de survie passe de 63,0 % en première classe à 24,2 % en troisième.
La composition des classes varie aussi. Les femmes représentent 94 passagers
sur 216 en première classe (43,5 %) et 144 sur 491 en troisième (29,3 %).
Comme les taux de survie diffèrent aussi selon le sexe, cette comparaison
ne permet pas d'isoler l'effet de la classe sur la survie.

Les passagers avec un proche à bord ont un taux de survie de 50,6 %, contre
30,4 % pour ceux sans proche déclaré. La variable `Family` regroupe toutes les
familles dès qu'il y a un proche. On ne peut donc pas comparer les petites
et les grandes familles avec ces profils.

## Vérification du modèle

En relançant `main.py` avec les profils fournis, on retrouve 144 bonnes prédictions
sur les 179 passagers de validation (80,4 %). Parmi les 69 survivants de cet
échantillon, le modèle en identifie 37. Ce score porte sur la validation locale.
