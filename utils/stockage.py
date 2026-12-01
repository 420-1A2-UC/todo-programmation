# Module de stockage et de gestion simplifiée des tâches en format JSON.
# Ce wrapper gère la lecture, l'écriture et les opérations CRUD sur le fichier local taches.json.

import json
from pathlib import Path

# Chemin par défaut du fichier de données local.
FICHIER_PAR_DEFAUT = Path("taches.json")

# Ordre des priorités pour les tris.
ORDRE_PRIORITE = {"Élevée": 1, "Moyenne": 2, "Faible": 3}


# Charge la liste des tâches depuis le fichier JSON.
# Retourne une liste vide si le fichier n'existe pas ou est invalide.
def charger_taches(chemin: Path | str = FICHIER_PAR_DEFAUT) -> list[dict]:
    fichier = Path(chemin)
    if not fichier.exists():
        return []

    try:
        with open(fichier, "r", encoding="utf-8") as f:
            donnees = json.load(f)
            if isinstance(donnees, list):
                return donnees
            return []
    except (json.JSONDecodeError, OSError):
        return []


# Sauvegarde la liste complète des tâches dans le fichier JSON.
# Retourne True en cas de succès, False en cas d'erreur.
def sauvegarder_taches(taches: list[dict], chemin: Path | str = FICHIER_PAR_DEFAUT) -> bool:
    fichier = Path(chemin)
    try:
        with open(fichier, "w", encoding="utf-8") as f:
            json.dump(taches, f, ensure_ascii=False, indent=2)
        return True
    except OSError:
        return False


# Calcule le prochain identifiant unique disponible (auto-incrément).
def generer_prochain_id(taches: list[dict] | None = None) -> int:
    if taches is None:
        taches = charger_taches()

    ids_existants = [t["id"] for t in taches if isinstance(t, dict) and "id" in t and isinstance(t["id"], int)]
    if not ids_existants:
        return 1
    return max(ids_existants) + 1


# Ajoute une nouvelle tâche avec un identifiant unique calculé automatiquement et sauvegarde les données.
# Retourne le dictionnaire représentant la tâche créée.
def ajouter_tache(
    titre: str,
    description: str = "",
    responsable: str = "Non assigné",
    priorite: str = "Moyenne",
    date_limite: str = "",
    statut: str = "À faire",
    chemin: Path | str = FICHIER_PAR_DEFAUT,
) -> dict:
    taches = charger_taches(chemin)
    nouvel_id = generer_prochain_id(taches)

    nouvelle_tache = {
        "id": nouvel_id,
        "titre": titre.strip(),
        "description": description.strip(),
        "responsable": responsable.strip() or "Non assigné",
        "priorite": priorite.strip() or "Moyenne",
        "date_limite": date_limite.strip(),
        "statut": statut.strip() or "À faire",
    }

    taches.append(nouvelle_tache)
    sauvegarder_taches(taches, chemin)
    return nouvelle_tache


# Recherche une tâche par son identifiant unique.
# Retourne le dictionnaire de la tâche ou None si elle n'existe pas.
def trouver_tache_par_id(id_tache: int, chemin: Path | str = FICHIER_PAR_DEFAUT) -> dict | None:
    taches = charger_taches(chemin)
    for tache in taches:
        if tache.get("id") == id_tache:
            return tache
    return None


# Met à jour les informations d'une tâche existante à partir de son identifiant.
# Retourne True si la tâche a été trouvée et mise à jour, False sinon.
def modifier_tache(
    id_tache: int,
    chemin: Path | str = FICHIER_PAR_DEFAUT,
    **modifications: object,
) -> bool:
    taches = charger_taches(chemin)
    for tache in taches:
        if tache.get("id") == id_tache:
            for cle, valeur in modifications.items():
                if cle != "id" and valeur is not None:
                    tache[cle] = str(valeur).strip() if isinstance(valeur, str) else valeur
            sauvegarder_taches(taches, chemin)
            return True
    return False


# Modifie le statut d'une tâche existante.
# Retourne True si le statut a été modifié, False sinon.
def modifier_statut(
    id_tache: int,
    nouveau_statut: str,
    chemin: Path | str = FICHIER_PAR_DEFAUT,
) -> bool:
    return modifier_tache(id_tache=id_tache, chemin=chemin, statut=nouveau_statut)


# Supprime une tâche à partir de son identifiant.
# Retourne True si la tâche existait et a été supprimée, False sinon.
def supprimer_tache(id_tache: int, chemin: Path | str = FICHIER_PAR_DEFAUT) -> bool:
    taches = charger_taches(chemin)
    taches_filtrees = [t for t in taches if t.get("id") != id_tache]

    if len(taches_filtrees) == len(taches):
        return False

    sauvegarder_taches(taches_filtrees, chemin)
    return True


# Recherche les tâches contenant le mot-clé dans leur titre ou leur description (insensible à la casse).
def rechercher_taches(mot_cle: str, chemin: Path | str = FICHIER_PAR_DEFAUT) -> list[dict]:
    mot_cle_propre = mot_cle.strip().lower()
    if not mot_cle_propre:
        return []

    taches = charger_taches(chemin)
    resultats = []
    for tache in taches:
        titre = str(tache.get("titre", "")).lower()
        description = str(tache.get("description", "")).lower()
        if mot_cle_propre in titre or mot_cle_propre in description:
            resultats.append(tache)
    return resultats


# Calcule le résumé des tâches (total et décompte par statut).
def obtenir_resume(chemin: Path | str = FICHIER_PAR_DEFAUT) -> dict[str, int]:
    taches = charger_taches(chemin)
    resume = {
        "total": len(taches),
        "a_faire": 0,
        "en_cours": 0,
        "terminee": 0,
    }

    for tache in taches:
        statut = str(tache.get("statut", "")).strip().lower()
        if statut in ("à faire", "a faire"):
            resume["a_faire"] += 1
        elif statut in ("en cours", "encours"):
            resume["en_cours"] += 1
        elif statut in ("terminée", "terminee", "termine"):
            resume["terminee"] += 1

    return resume


# Trie une liste de tâches selon un critère donné ("id", "priorite", ou "date_limite").
def trier_taches(taches: list[dict], critere: str = "id") -> list[dict]:
    if critere == "priorite":
        return sorted(taches, key=lambda t: ORDRE_PRIORITE.get(str(t.get("priorite")), 99))
    if critere == "date_limite":
        return sorted(taches, key=lambda t: str(t.get("date_limite", "")))
    return sorted(taches, key=lambda t: t.get("id", 0))
