# Guide de contribution

Ce guide explique la marche à suivre pour travailler en équipe sur le projet, créer une branche, implémenter une commande et proposer vos modifications avec une demande de fusion (Pull Request).

## Vue d'ensemble de l'architecture

Le projet repose sur des niveaux d'abstraction clairs :

1. Point d'entrée (`main.py`) : initialise et lance le programme.
2. Gestionnaire d'application (`app.py`) : contrôle l'état et le cycle de vie de l'application (`Application`).
3. Système de commandes et menu (`utils/cli.py`) : gère l'affichage du menu et exécute les objets `Commande` enregistrés.
4. Wrapper de stockage (`utils/stockage.py`) : gère la persistance JSON (`taches.json`), les identifiants uniques et les opérations de données.
5. Actions de commandes (`commande/`) : implémente la logique métier de chaque commande (ex: `commande/exemple.py`).

```text
main.py ──> Application (app.py) ──> Menu CLI (utils/cli.py) ──> Commande ──> Stockage JSON (utils/stockage.py)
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

Le dossier `commande/` contient les implémentations des commandes et le dossier `utils/` fournit les outils CLI et de stockage.

### L'objet Commande et le registre

Le fichier `utils/cli.py` définit la classe `Commande` et un registre central sous forme de dictionnaire (`COMMANDES`).

Chaque commande est encapsulée dans un objet `Commande` contenant :
- Une clé texte (le numéro du choix dans le menu, par exemple `"1"`, `"2"`, `"3"`)
- Un titre descriptif (affiché dans le menu console)
- Une fonction Python (`action`) exécutée lorsque l'utilisateur sélectionne cette option

Le menu principal affiche automatiquement toutes les commandes enregistrées et exécute la méthode `commande.executer()` correspondante.

### La fonction d'enregistrement

La fonction `enregistrer_commande` (disponible dans `utils.cli`) permet d'associer un numéro, un libellé et une fonction :

```python
from utils.cli import enregistrer_commande

enregistrer_commande("1", "Ajouter une tâche", action_ajouter)
```

## 3. Comment implémenter ou ajouter une commande

Un exemple complet et prêt à l'emploi est disponible dans `commande/exemple.py`. Vous pouvez vous en inspirer pour créer vos propres fonctionnalités.

### Exemple de commande complète (`commande/exemple.py`)

Le fichier `commande/exemple.py` montre comment demander des informations à l'utilisateur, valider ses entrées et sauvegarder la tâche avec le wrapper `stockage` :

```python
from utils import stockage
from utils.cli import enregistrer_commande

def action_ajouter_exemple() -> None:
    print("\n--- AJOUTER UNE TÂCHE (EXEMPLE) ---")
    titre = input("Titre de la tâche : ").strip()
    if not titre:
        print("Erreur : le titre ne peut pas être vide.")
        return
    
    description = input("Description : ").strip()
    responsable = input("Responsable : ").strip() or "Non assigné"
    
    print("Priorité : 1. Faible | 2. Moyenne | 3. Élevée")
    choix = input("Votre choix (1-3) [défaut: 2] : ").strip()
    priorite = {"1": "Faible", "2": "Moyenne", "3": "Élevée"}.get(choix, "Moyenne")
    
    date_limite = input("Date limite (ex: 2026-12-13 ou optionnel) : ").strip()

    # Sauvegarde automatique dans taches.json avec génération d'identifiant unique
    tache = stockage.ajouter_tache(
        titre=titre,
        description=description,
        responsable=responsable,
        priorite=priorite,
        date_limite=date_limite,
        statut="À faire",
    )
    
    print(f"Tâche #{tache['id']} '{titre}' créée avec succès !")

def enregistrer_exemple() -> None:
    enregistrer_commande("1", "Ajouter une tâche (exemple)", action_ajouter_exemple)
```

## 4. Utilisation du wrapper de stockage (`utils/stockage.py`)

Pour que personne n'ait à gérer manuellement l'ouverture des fichiers, les erreurs de décodage ou les identifiants uniques, le module `utils/stockage.py` fournit des fonctions prêtes à l'emploi.

Consultez le guide complet [STOCKAGE.md](STOCKAGE.md) pour la documentation détaillée de chaque fonction et des exemples supplémentaires.

```python
from utils import stockage

# 1. Récupérer toutes les tâches (liste de dictionnaires)
taches = stockage.charger_taches()

# 2. Ajouter une tâche (génère automatiquement l'ID et sauvegarde le JSON)
nouvelle_tache = stockage.ajouter_tache(
    titre="Préparer le rapport",
    description="Remplir le tableau des algorithmes",
    responsable="Alex",
    priorite="Élevée",
    date_limite="2026-12-13",
    statut="À faire",
)

# 3. Trouver une tâche par son identifiant
tache = stockage.trouver_tache_par_id(1)  # Renvoie le dict ou None

# 4. Modifier les champs d'une tâche
stockage.modifier_tache(1, description="Nouvelle description", priorite="Faible")

# 5. Mettre à jour le statut d'une tâche
stockage.modifier_statut(1, "En cours")  # "À faire", "En cours", "Terminée"

# 6. Supprimer une tâche par son identifiant
succes = stockage.supprimer_tache(1)  # Renvoie True si supprimée, False sinon

# 7. Rechercher des tâches par mot-clé (titre ou description)
resultats = stockage.rechercher_taches("rapport")

# 8. Obtenir le résumé global
resume = stockage.obtenir_resume()
# Résultat : {"total": 5, "a_faire": 2, "en_cours": 2, "terminee": 1}

# 9. Trier une liste de tâches
taches_triees = stockage.trier_taches(taches, critere="priorite")  # "id", "priorite", "date_limite"
```

## 5. Règles de style et bonnes pratiques

- Utilisez des commentaires débutant par `#` pour documenter vos fonctions et modules (évitez les docstrings avec triples guillemets).
- Ajoutez des annotations de type sur les fonctions (`def ma_fonction() -> None:`).
- Validez les entrées utilisateur pour éviter les erreurs lors de la saisie de dates, de nombres ou de champs vides.
- Gardez des fonctions courtes avec une seule responsabilité pour faciliter la relecture et les tests.
