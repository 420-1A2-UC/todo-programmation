# Gestionnaire de tâches

Consultez le fichier `Mini_Projet_Gestion_Taches_Python.pdf` pour les consignes complètes du projet.

Les tâches à réaliser sont répertoriées dans l'onglet **Issues**. Vous pouvez suivre l'avancement global dans l'onglet **Projects**.

## Architecture globale

Le projet est découpé en modules simples :

- `main.py` : Point d'entrée du programme.
- `app.py` : Gestion du cycle de vie de l'application (démarrage, boucle, arrêt).
- `utils/` : Boîte à outils utilitaires du projet :
  - `utils/cli.py` : Gestion de l'affichage du menu console et registre dynamique des commandes.
  - `utils/stockage.py` : Wrapper de persistance JSON (`taches.json`) et manipulation des données (ajout, recherche, modification, suppression). Voir le guide complet [STOCKAGE.md](STOCKAGE.md).
- `commande/` : Dossier contenant les actions du menu et un exemple d'implémentation (`exemple.py`).

## Contribuer au projet

Pour contribuer :
1. Créez votre propre branche à partir de `master`.
2. Travaillez sur votre fonctionnalité.
3. Ouvrez une Pull Request (PR) pour fusionner votre code dans `master`.

Consultez le fichier [CONTRIBUTING.md](CONTRIBUTING.md) pour le guide complet sur la structure des commandes et la façon d'en ajouter de nouvelles.

## Lancement de l'application

```bash
python main.py
```

Ou avec `uv` :

```bash
uv run python main.py
```
