# Guide du wrapper de stockage

Ce document explique le fonctionnement du module `utils/stockage.py` et comment l'utiliser dans les commandes du projet.

## Pourquoi ce wrapper existe

Le wrapper de stockage permet de sauvegarder et manipuler les tâches dans le fichier local `taches.json` sans avoir à gérer manuellement l'ouverture des fichiers, le format JSON ou les erreurs d'entrée-sortie.

Il prend en charge :
- La lecture et l'écriture dans le fichier `taches.json`
- La création automatique des identifiants uniques (auto-incrément)
- Les opérations courantes : ajout, recherche, modification, changement de statut, suppression, résumé et tri

## Structure d'une tâche

Chaque tâche est représentée par un dictionnaire Python avec les champs suivants :

```python
{
    "id": 1,                          # Entier unique généré automatiquement (int)
    "titre": "Rédiger le rapport",    # Titre obligatoire (str)
    "description": "Détails...",      # Description de la tâche (str, optionnel)
    "responsable": "Alex",            # Nom de la personne assignée (str, défaut: "Non assigné")
    "priorite": "Élevée",             # "Faible", "Moyenne" ou "Élevée" (str, défaut: "Moyenne")
    "date_limite": "2026-12-10",      # Date au format texte "AAAA-MM-JJ" (str, optionnel)
    "statut": "À faire"               # "À faire", "En cours" ou "Terminée" (str, défaut: "À faire")
}
```

## Importer le module

Pour utiliser le wrapper dans votre fichier de commande, importez-le depuis le dossier `utils` :

```python
from utils import stockage
```

## Liste des fonctions disponibles

### 1. Charger toutes les tâches (`charger_taches`)

Lit le fichier `taches.json` et renvoie la liste complète des tâches. Si le fichier n'existe pas encore ou s'il est vide, la fonction renvoie une liste vide `[]`.

```python
taches = stockage.charger_taches()

for tache in taches:
    print(f"#{tache['id']} : {tache['titre']} [{tache['statut']}]")
```

### 2. Ajouter une tâche (`ajouter_tache`)

Crée une nouvelle tâche, calcule automatiquement son prochain identifiant unique (`id`), enregistre immédiatement le fichier `taches.json` et renvoie le dictionnaire de la tâche créée.

```python
nouvelle_tache = stockage.ajouter_tache(
    titre="Préparer la présentation",
    description="Créer les diapositives pour la revue de projet",
    responsable="Sam",
    priorite="Élevée",
    date_limite="2026-12-15",
    statut="À faire"
)

print(f"Tâche créée avec l'identifiant #{nouvelle_tache['id']}")
```

### 3. Trouver une tâche par son identifiant (`trouver_tache_par_id`)

Cherche une tâche précise à partir de son numéro d'identifiant. Renvoie le dictionnaire de la tâche si elle existe, ou `None` si aucun identifiant ne correspond.

```python
tache = stockage.trouver_tache_par_id(1)

if tache is not None:
    print(f"Tâche trouvée : {tache['titre']}")
else:
    print("Aucune tâche trouvée avec cet identifiant.")
```

### 4. Modifier une tâche (`modifier_tache`)

Met à jour un ou plusieurs champs d'une tâche existante et enregistre la modification dans le fichier JSON. Renvoie `True` si la tâche a été trouvée et modifiée, ou `False` sinon.

```python
succes = stockage.modifier_tache(
    id_tache=1,
    description="Nouvelle description mise à jour",
    priorite="Faible"
)

if succes:
    print("Tâche modifiée avec succès.")
else:
    print("Erreur : identifiant introuvable.")
```

### 5. Modifier le statut d'une tâche (`modifier_statut`)

Raccourci pour changer directement l'état d'avancement d'une tâche (`"À faire"`, `"En cours"`, `"Terminée"`). Renvoie `True` en cas de succès, `False` si l'identifiant n'existe pas.

```python
succes = stockage.modifier_statut(id_tache=1, nouveau_statut="En cours")

if succes:
    print("Statut mis à jour.")
```

### 6. Supprimer une tâche (`supprimer_tache`)

Supprime définitivement une tâche du fichier JSON à partir de son identifiant. Renvoie `True` si la tâche a été supprimée, `False` si l'identifiant n'a pas été trouvé.

```python
succes = stockage.supprimer_tache(1)

if succes:
    print("Tâche supprimée avec succès.")
else:
    print("Aucune tâche ne porte cet identifiant.")
```

### 7. Rechercher des tâches par mot-clé (`rechercher_taches`)

Cherche toutes les tâches dont le titre ou la description contient le texte recherché. La recherche n'est pas sensible à la casse (majuscules et minuscules sont traitées de la même façon).

```python
resultats = stockage.rechercher_taches("rapport")

print(f"{len(resultats)} tâche(s) trouvée(s) :")
for t in resultats:
    print(f"- #{t['id']} {t['titre']}")
```

### 8. Obtenir le résumé global (`obtenir_resume`)

Calcule le nombre total de tâches ainsi que le décompte par statut.

```python
resume = stockage.obtenir_resume()

print(f"Total des tâches : {resume['total']}")
print(f"À faire          : {resume['a_faire']}")
print(f"En cours        : {resume['en_cours']}")
print(f"Terminées       : {resume['terminee']}")
```

### 9. Trier une liste de tâches (`trier_taches`)

Trie une liste de tâches selon l'un des trois critères supportés :
- `"id"` : tri par identifiant croissant (par défaut)
- `"priorite"` : tri par ordre d'importance (Élevée, Moyenne, Faible)
- `"date_limite"` : tri chronologique selon la date limite

```python
taches = stockage.charger_taches()

# Tri par priorité
taches_par_priorite = stockage.trier_taches(taches, critere="priorite")

# Tri par date limite
taches_par_date = stockage.trier_taches(taches, critere="date_limite")
```

## Exemple d'utilisation dans une commande

Voici comment utiliser le wrapper pour afficher la liste des tâches dans une commande du menu :

```python
from utils import stockage

def action_afficher_taches() -> None:
    taches = stockage.charger_taches()
    if not taches:
        print("\nAucune tâche enregistrée pour le moment.")
        return

    # Tri par priorité avant l'affichage
    taches_triees = stockage.trier_taches(taches, critere="priorite")

    print("\n--- LISTE DES TÂCHES ---")
    for t in taches_triees:
        print(f"#{t['id']} | {t['titre']} | Responsable: {t['responsable']} | Priorité: {t['priorite']} | Statut: {t['statut']}")
```
