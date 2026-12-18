# Soutenance du 12 janvier 2027

Prévoir 20 minutes de présentation et de démonstration puis 5 minutes de questions. Répéter avec les deux comptes connectés sur des profils distincts. Préparer une branche avant la séance et conserver des captures de chaque étape dans les annexes des slides.

## Déroulé proposé

1. **Fabien, 2 min** — présenter le notebook et le besoin de reproductibilité.
2. **Yusuf, 4 min** — expliquer les données, le regroupement des proches, les valeurs manquantes et la matrice de confusion.
3. **Fabien, 4 min** — parcourir les deux schémas d’architecture et les contrôles de la branche.
4. **Binôme, 9 min** — effectuer la démonstration ci-dessous. Pendant les contrôles, montrer le Kanban et les contributions de chacun.
5. **Yusuf, 1 min** — expliquer la différence entre précision et rappel et proposer une validation par famille.

## Démonstration après la première fusion

Dans un dossier de travail vide, cloner le dépôt et ouvrir le rapport obtenu.

```sh
git clone https://github.com/fabien-web/titanic-survival-prediction.git
cd titanic-survival-prediction
uv sync
uv run python main.py
uv run ruff check
uv run ruff format --check
uv run pytest
git switch -c feature/demo-foret
```

1. Montrer le clone, les 891 observations et le rapport local.
2. Montrer les contrôles Ruff et pytest réussis.
3. Sur la branche de démo, modifier par exemple le nombre d’arbres dans config.py. Relancer le pipeline et vérifier les résultats avant de mettre à jour la documentation. Créer une issue dédiée, commiter, pousser la branche et ouvrir la PR en liant l’issue.
4. Ouvrir Actions et montrer les étapes de la CI. Vérifier que la publication est ignorée sur PR.
5. L’autre membre inspecte le diff et utilise **Review changes → Approve**. Fusionner après la CI verte.
6. Sur le run de main, attendre le calcul puis choisir **Review deployments → production → Approve and deploy** avec un compte habilité. Vérifier le commit et les paramètres sur Pages.
7. Afficher le Kanban, l’issue clôturée et les contributions des deux membres.

Si le réseau tombe, montrer les captures préparées et le rapport local. Après la soutenance, transmettre le lien du dépôt à l’enseignante et déposer sur Moodle les slides contenant aussi l’URL Pages, sous le nom groupX_soutenance_projet avec votre numéro de groupe.
