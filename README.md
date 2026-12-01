# Gestionnaire de tâches

Consultez le fichier `Mini_Projet_Gestion_Taches_Python.pdf` pour les consignes complètes du projet.

Les tâches à réaliser sont répertoriées dans l'onglet **Issues**. Vous pouvez suivre l'avancement global dans l'onglet **Projects**.

## Architecture globale

Le projet est découpé en trois couches simples :

- `main.py` : Point d'entrée du programme.
- `app.py` : Gestion du cycle de vie de l'application (démarrage, boucle, arrêt).
- `commande/` : Module contenant le menu (`cli.py`), le registre des commandes et un exemple d'implémentation (`exemple.py`).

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
