# Guide de contribution

Ce guide explique comment créer une branche, enregistrer tes modifications et proposer une pull request sur GitHub.

## 1. Mettre à jour le projet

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

Rendez-vous ensuite sur GitHub pour ouvrir une Pull Request vers la branche `master`.

## 2. Structure et fonctionnement des commandes

Le dossier `commande/` contient les implémentations des commandes et le dossier `utils/` fournit les outils CLI et de stockage.

### L'objet Commande et le registre

Le fichier `utils/cli.py` définit la classe `Commande` et un registre central sous forme de dictionnaire (`COMMANDES`).

Vérifie l'état de tes fichiers, ajoute-les puis crée un commit avec un message qui résume ce que tu as fait :

Le menu principal affiche automatiquement toutes les commandes enregistrées et exécute la méthode `commande.executer()` correspondante.

### La fonction d'enregistrement

La fonction `enregistrer_commande` (disponible dans `utils.cli`) permet d'associer un numéro, un libellé et une fonction :

```python
from utils.cli import enregistrer_commande

enregistrer_commande("1", "Ajouter une tâche", action_ajouter)
```

Évite les messages vagues comme `fix` ou `test`.

## 5. Envoyer la branche sur GitHub

Pour le premier envoi de ta branche :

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

1. Ouvre la page du dépôt sur GitHub.
2. Clique sur Compare & pull request.
3. Remplis le titre et décris brièvement tes changements.
4. Clique sur Create pull request.
