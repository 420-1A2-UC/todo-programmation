# Gestionnaire de tâches

Application console de gestion de tâches développée en Python dans le cadre du cours d'introduction aux algorithmes.

Le document `Mini_Projet_Gestion_Taches_Python.pdf` contient les consignes détaillées et les critères d'évaluation.

## Prérequis et installation

Le projet utilise `uv` pour gérer l'environnement Python.

Si `uv` n'est pas installé sur ta machine :

- macOS et Linux :
  ```bash
  curl -LsSf https://astral.sh/uv/install.sh | sh
  ```
- Windows (PowerShell) :
  ```powershell
  powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
  ```
- Avec pip :
  ```bash
  pip install uv
  ```

## Lancer l'application

Pour exécuter le programme :

```bash
uv run python main.py
```

Sans `uv`, tu peux aussi utiliser directement Python 3 :

```bash
python main.py
```

## Organisation et suivi du travail

- Onglet Issues : liste des tâches à réaliser et des fonctionnalités à développer.
- Onglet Projects : tableau de bord pour suivre l'avancement global de l'équipe.

## Contribution

Pour participer au développement (création de branche, commits, push et pull requests), consulte le [guide de contribution](CONTRIBUTING.md).
