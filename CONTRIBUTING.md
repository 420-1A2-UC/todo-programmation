# Guide de contribution

Ce guide explique comment créer une branche, enregistrer tes modifications et proposer une pull request sur GitHub.

## 1. Mettre à jour le projet

Place-toi sur la branche principale et récupère les derniers changements :

```bash
git checkout master
git pull
```

## 2. Créer une branche

Ne travaille pas directement sur `master`. Crée une branche avec un nom descriptif en minuscules, sans espaces ni accents (par exemple `feature/ajout-tache` ou `fix/correction-boucle`) :

```bash
git checkout -b feature/nom-de-branche
```

## 3. Tester les modifications

Si `uv` n'est pas encore installé sur ta machine :

- macOS et Linux : `curl -LsSf https://astral.sh/uv/install.sh | sh`
- Windows (PowerShell) : `powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"`
- Avec pip : `pip install uv`

Pour tester le code localement :

```bash
uv run python main.py
```

## 4. Enregistrer les changements

Vérifie l'état de tes fichiers, ajoute-les puis crée un commit avec un message qui résume ce que tu as fait :

```bash
git status
git add .
git commit -m "Ajout de la validation des entrées"
```

Évite les messages vagues comme `fix` ou `test`.

## 5. Envoyer la branche sur GitHub

Pour le premier envoi de ta branche :

```bash
git push -u origin feature/nom-de-branche
```

Pour les envois suivants sur la même branche, un simple `git push` suffit.

## 6. Ouvrir une pull request

1. Ouvre la page du dépôt sur GitHub.
2. Clique sur Compare & pull request.
3. Remplis le titre et décris brièvement tes changements.
4. Clique sur Create pull request.
