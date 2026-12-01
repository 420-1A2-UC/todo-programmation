# Guide de contribution

Ce guide explique la marche à suivre pour travailler en équipe sur le projet, créer une branche, implémenter une commande et proposer vos modifications avec une demande de fusion (Pull Request).

## Vue d'ensemble de l'architecture

Le projet repose sur trois niveaux d'abstraction :

1. Point d'entrée (`main.py`) : initialise et lance le programme.
2. Gestionnaire d'application (`app.py`) : contrôle l'état et le cycle de vie de l'application (`Application`).
3. Système de commandes (`commande/cli.py`) : gère l'affichage du menu et exécute les objets `Commande` enregistrés.

```text
main.py ──> Application (app.py) ──> Menu CLI (commande/cli.py) ──> Commande.executer()
```

## 1. Flux de travail avec Git

Chaque fonctionnalité doit être développée sur sa propre branche afin d'éviter les conflits.

### Créer une branche

Avant de commencer une tâche, assurez-vous d'être sur la branche principale à jour, puis créez votre branche :

```bash
git checkout master
git pull
git checkout -b feature/nom-de-votre-tache
```

Nommez votre branche selon la tâche à réaliser (par exemple `feature/ajouter-tache` ou `feature/supprimer-tache`).

### Tester vos changements

Lancez le programme en local pour vérifier que tout fonctionne :

```bash
python main.py
```

Ou si vous utilisez `uv` :

```bash
uv run python main.py
```

### Sauvegarder et envoyer vos modifications

Une fois votre travail terminé et testé :

```bash
git add .
git commit -m "Description claire de vos modifications"
git push -u origin feature/nom-de-votre-tache
```

Rendez-vous ensuite sur GitHub pour ouvrir une Pull Request vers la branche `master`.

## 2. Structure et fonctionnement des commandes

Le dossier `commande/` contient le système de menu et les actions associées.

### L'objet Commande et le registre

Le fichier `commande/cli.py` définit la classe `Commande` et un registre central sous forme de dictionnaire (`COMMANDES`).

Chaque commande est encapsulée dans un objet `Commande` contenant :
- Une clé texte (le numéro du choix dans le menu, par exemple `"1"`, `"2"`, `"3"`)
- Un titre descriptif (affiché dans le menu console)
- Une fonction Python (`action`) exécutée lorsque l'utilisateur sélectionne cette option

Le menu principal affiche automatiquement toutes les commandes enregistrées et exécute la méthode `commande.executer()` correspondante.

### La fonction d'enregistrement

La fonction `enregistrer_commande` permet d'associer un numéro, un libellé et une fonction :

```python
enregistrer_commande("1", "Ajouter une tâche", action_ajouter)
```

## 3. Comment implémenter ou ajouter une commande

Un exemple complet et prêt à l'emploi est disponible dans `commande/exemple.py`. Vous pouvez vous en inspirer pour créer vos propres fonctionnalités.

### Exemple de commande complète (`commande/exemple.py`)

Le fichier `commande/exemple.py` montre comment demander des informations à l'utilisateur, valider ses entrées et confirmer la création :

```python
from commande.cli import enregistrer_commande

def action_ajouter_exemple() -> None:
    print("\n--- AJOUTER UNE TÂCHE (EXEMPLE) ---")
    titre = input("Titre de la tâche : ").strip()
    if not titre:
        print("Erreur : le titre ne peut pas être vide.")
        return
    
    description = input("Description : ").strip()
    responsable = input("Responsable : ").strip() or "Non assigné"
    
    print("Priorité : 1. Faible | 2. Moyenne | 3. Élevée")
    choix = input("Votre choix (1-3) : ").strip()
    priorite = {"1": "Faible", "2": "Moyenne", "3": "Élevée"}.get(choix, "Moyenne")
    
    print(f"Tâche '{titre}' créée avec succès (Responsable: {responsable}, Priorité: {priorite}).")

def enregistrer_exemple() -> None:
    enregistrer_commande("1", "Ajouter une tâche (exemple)", action_ajouter_exemple)
```

### Modifier une commande existante

Pour implémenter l'une des fonctionnalités prévues :

1. Créez un fichier dans le dossier `commande/` (par exemple `commande/ajouter.py` ou `commande/supprimer.py`).
2. Définissez votre fonction d'action en validant les saisies.
3. Enregistrez votre fonction avec `enregistrer_commande` dans `cli.py` ou via une fonction d'enregistrement dédiée.

### Ajouter une nouvelle option

Pour ajouter une nouvelle option dans le menu :

```python
from commande.cli import enregistrer_commande

def action_exporter() -> None:
    print("\nExportation des tâches en cours...")

enregistrer_commande("8", "Exporter les tâches", action_exporter)
```

## 4. Règles de style et bonnes pratiques

- Utilisez des commentaires débutant par `#` pour documenter vos fonctions et modules (évitez les docstrings avec triples guillemets).
- Ajoutez des annotations de type sur les fonctions (`def ma_fonction() -> None:`).
- Validez les entrées utilisateur pour éviter les erreurs lors de la saisie de dates, de nombres ou de champs vides.
- Gardez des fonctions courtes avec une seule responsabilité pour faciliter la relecture et les tests.
