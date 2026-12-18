# Architecture et méthode

## Parcours fonctionnel

```mermaid
flowchart TD
  A[CSV locaux facultatifs] --> B[Validation des colonnes et des valeurs]
  B --> C[Regroupement par classe, sexe et présence familiale]
  D[Effectifs versionnés] --> E[891 observations sans identifiants]
  C --> E
  E --> F[Partition stratifiée, graine 42]
  F --> G[712 observations pour ajuster la forêt]
  F --> H[179 observations de validation]
  G --> I[Évaluation]
  H --> I
  I --> J[Rapport HTML et métriques JSON]
  I --> K[Réentraînement sur les 891 exemples]
  K --> L[Modèle sauvegardé]
  L --> M[Prédictions locales si test.csv existe]
```

## Modules et livraison

```mermaid
flowchart LR
  A[main.py] --> P[data_preprocessing.py]
  A --> T[model_training.py]
  A --> V[model_evaluation.py]
  V --> T
  A --> R[report.py et report.html]
  C[src/config.py] --> A
  PR[Pull request] --> Q[uv sync, Ruff et pytest]
  Q --> B[Revue par un autre membre]
  B --> S[Fusion sur main]
  S --> U[Nouvelle CI sur main]
  U --> A
  R --> H[Artefact reports]
  H --> E[Approbation production]
  E --> G[GitHub Pages]
```

Les modules Python vivent dans `src/`. Le fichier `uv.lock` fige les versions de bibliothèques. La CI utilise un jeton en lecture pour le code. Seul le job de publication dispose des droits Pages et OIDC. Le site contient le rapport et ses métriques. Les CSV, les prédictions individuelles et les modèles restent locaux.

## Variables et limites

- **Pclass** conserve la classe tarifaire. **Female** encode le champ Sex. **Family** vaut 1 si SibSp + Parch est strictement positif. Aucun de ces champs n’est manquant dans les données annotées. La préparation rejette une valeur utile manquante ou un identifiant dupliqué.
- Les colonnes Age (177 absences), Cabin (687) et Embarked (2) sont écartées. Cela conserve les 891 observations, mais le modèle ne tient pas compte de l’âge.
- Dans chaque profil, `size` compte les observations et `sum` les survivants. La fonction expand répète les combinaisons selon ces effectifs. Les comptes et la cible sont exclus des entrées du modèle. La séparation dépend de cet ordre canonique et de la graine 42.
- Les ensembles peuvent contenir des personnes différentes au profil identique ou appartenant à la même famille. Une validation groupée par famille sur les données locales permettrait de tester la généralisation à de nouvelles familles. Les associations historiques ne justifient aucune décision individuelle contemporaine.

## Lecture de la matrice

| Réalité | Décès prédit | Survie prédite |
|---|---:|---:|
| Décès | 107 | 3 |
| Survie | 32 | 37 |

La diagonale contient 144 bonnes réponses. Sur 40 prédictions de survie, 37 sont justes. Parmi les 69 survivants, 32 sont classés à tort comme décédés. Pour réduire ces erreurs, on pourrait comparer des seuils sur des plis internes d’entraînement avant une nouvelle évaluation indépendante.
