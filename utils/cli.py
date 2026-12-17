# Module CLI gérant le menu interactif et le registre des commandes.

from dataclasses import dataclass
from datetime import datetime
from typing import Callable

# Importer la gestion de stockage
from utils import stockage

# Type d'une action de commande : fonction sans argument ne retournant rien.
TypeAction = Callable[[], None]


# Représente une commande de haut niveau dans le système.
@dataclass
class Commande:
    cle: str
    titre: str
    action: TypeAction

    # Exécute l'action associée à la commande.
    def executer(self) -> None:
        self.action()


# Registre des commandes du menu.
# Clé : numéro du choix (ex: "1")
# Valeur : instance de Commande (contenant clé, titre et fonction action).
COMMANDES: dict[str, Commande] = {}


# Enregistre ou met à jour une commande dans le menu.
def enregistrer_commande(cle: str, titre: str, action: TypeAction) -> Commande:
    commande = Commande(cle=cle, titre=titre, action=action)
    COMMANDES[cle] = commande
    return commande


# Actions par défaut (exemples de base à implémenter par l'équipe).
def action_ajouter() -> None:
    # Le titre est obligatoire.
    titre = input("Entrez le titre : ").strip()
    if not titre:
        print("Le titre ne peut pas être vide.")
        return

    description = input("Entrez la description : ").strip()
    responsable = input("Entrez le responsable : ").strip()

    priorites = {"a": "Faible", "b": "Moyenne", "c": "Élevée", "": "Moyenne"}
    while True:
        print("    a. Faible\n    b. Moyenne\n    c. Élevée")
        choix = input("Entrez la priorité [défaut: b] : ").strip().lower()
        if choix in priorites:
            priorite = priorites[choix]
            break
        print("Option invalide.")

    # La date limite est optionnelle, mais doit être valide si elle est saisie.
    while True:
        date_limite = input("Entrez la date de fin (AAAA-MM-JJ, optionnel) : ").strip()
        if not date_limite:
            break
        try:
            date_limite = datetime.strptime(date_limite, "%Y-%m-%d").date().isoformat()
            break
        except ValueError:
            print("Format de date invalide. Veuillez entrer la date au format AAAA-MM-JJ.")

    statuts = {"1": "À faire", "2": "En cours", "3": "Terminée", "": "À faire"}
    while True:
        print("    1. À faire\n    2. En cours\n    3. Terminée")
        choix = input("Entrez le statut [défaut: 1] : ").strip()
        if choix in statuts:
            statut = statuts[choix]
            break
        print("Option invalide.")

    # L'identifiant est attribué automatiquement par le stockage.
    tache = stockage.ajouter_tache(titre, description, responsable, priorite, date_limite, statut)
    print(f"Tâche #{tache['id']} « {tache['titre']} » ajoutée avec succès.")


def action_afficher() -> None:
    # afficher les tache
    taches = stockage.charger_taches()
    if not taches:
        print("\nAucune tâche enregistrée pour le moment")
        return
    
    # demmender a l untilisateur quel choix de tri il veux
    print("Ordre : 1.  ordre d’ajout | 2. priorité | 3. date limite")
    choix = input("Votre choix (1-3) [défaut: 2] : ")
    ordre = {"1": "ordre d’ajout", "2": "priorite", "3": "date_limite"}.get(choix, "priorite")

    # tri les tache
    taches_triees = stockage.trier_taches(taches, critere=ordre)

    # les differente valeur qui vont etre inprimer
    for t in taches_triees:
        print(f"#{t['id']} | {t['titre']} | Responsable: {t['responsable']} | Priorité: {t['priorite']} | Statut: {t['statut']}| Date limite: {t['date_limite']}")



def action_rechercher() -> None:
    # rechercher un mot_cle
    mot_cle = input("\nentrer le mot rechercher : ")
    resultats = stockage.rechercher_taches(mot_cle)

    # afficher la tache trouver
    if not resultats:
        print("\nmot rechercher pas trouver")
    print()
    for t in resultats:
        print(f"#{t['id']} | {t['titre']} | Responsable: {t['responsable']} | Priorité: {t['priorite']} | Statut: {t['statut']}| Date limite: {t['date_limite']}")
        print()


def action_modifier() -> None:
    taches = stockage.charger_taches()
    if len(taches) == 0:
        print("Aucune tâche enregistrée.")
        return

    for t in taches:
        print(t["id"], "-", t["titre"])

    try:
        id_tache = int(input("ID de la tâche à modifier : ").strip())
    except ValueError:
        print("Identifiant invalide.")
        return

    tache = stockage.trouver_tache_par_id(id_tache)
    if tache is None:
        print("Tâche introuvable.")
        return

    titre = input("Nouveau titre : ").strip()
    if titre == "":
        titre = tache["titre"]

    description = input("Nouvelle description : ").strip()
    if description == "":
        description = tache["description"]

    responsable = input("Nouveau responsable : ").strip()
    if responsable == "":
        responsable = tache["responsable"]

    print("Priorité : 1. Faible | 2. Moyenne | 3. Élevée")
    choix = input("Votre choix (1-3) : ").strip()
    if choix == "1":
        priorite = "Faible"
    elif choix == "2":
        priorite = "Moyenne"
    elif choix == "3":
        priorite = "Élevée"
    else:
        priorite = tache["priorite"]

    date_limite = input("Nouvelle date limite : ").strip()
    if date_limite == "":
        date_limite = tache["date_limite"]

    stockage.modifier_tache(id_tache, titre=titre, description=description, responsable=responsable, priorite=priorite, date_limite=date_limite)
    print("Tâche modifiée avec succès.")


def action_modifier_statut() -> None:
    # charge les tâches
    taches = stockage.charger_taches()

    # arrête si la liste est vide
    if not taches:
        print("Aucune tâche enregistrée.")
        return

    # affiche la liste
    print("Tâches :")
    for tache in taches:
        print("ID :", tache["id"])
        print("Titre :", tache["titre"])
        print("Statut :", tache["statut"])
        print()

    # demande l'id
    try:
        id_tache = int(input("ID de la tâche à modifier : ").strip())
    except ValueError:
        print("Identifiant invalide.")
        return

    # cherche la tâche
    tache = stockage.trouver_tache_par_id(id_tache)
    if tache is None:
        print("Tâche introuvable.")
        return

    # choix des statuts
    statuts = {"1": "À faire", "2": "En cours", "3": "Terminée"}
    while True:
        print("1. À faire\n2. En cours\n3. Terminée")
        choix = input("Nouveau statut (1-3) : ").strip()

        if choix in statuts:
            nouveau_statut = statuts[choix]
            break

        # redemande si choix invalide
        print("Option invalide.")

    # enregistre le statut
    if stockage.modifier_statut(id_tache, nouveau_statut):
        print("Statut modifié avec succès.")
        print("Tâche :", id_tache, "-", tache["titre"])
        print("Nouveau statut :", nouveau_statut)
    else:
        print("Tâche introuvable.")


def action_supprimer() -> None:
    taches = stockage.charger_taches()
    if not taches:
        print("Aucune tâche enregistrée.")
        return

    print("Liste des tâches :")
    for t in taches:
        print(t["id"], "-", t["titre"])

    identifiant = input("Entrez l'identifiant : ").strip()
    if not identifiant.isdecimal():
        print("Identifiant invalide.")
        return

    # supprimer_tache retourne False si la tâche n'existe pas.
    if stockage.supprimer_tache(int(identifiant)):
        print("Tâche supprimée avec succès.")
    else:
        print("Aucune tâche trouvée avec cet identifiant.")


def action_resume() -> None:
    resume = stockage.obtenir_resume()
    print("--- RÉSUMÉ DES TÂCHES ---")
    print("Total :", resume["total"])
    print("À faire :", resume["a_faire"])
    print("En cours :", resume["en_cours"])
    print("Terminées :", resume["terminee"])


# Initialise le registre avec les commandes par défaut.
def initialiser_commandes() -> None:
    enregistrer_commande("1", "Ajouter une tâche", action_ajouter)
    enregistrer_commande("2", "Afficher les tâches", action_afficher)
    enregistrer_commande("3", "Rechercher une tâche", action_rechercher)
    enregistrer_commande("4", "Modifier une tâche", action_modifier)
    enregistrer_commande("5", "Modifier le statut d'une tâche", action_modifier_statut)
    enregistrer_commande("6", "Supprimer une tâche", action_supprimer)
    enregistrer_commande("7", "Afficher le résumé des tâches", action_resume)


# Initialisation au chargement du module.
initialiser_commandes()


# Affiche dynamiquement les options du menu principal.
def afficher_menu() -> None:
    print("\n" + "=" * 36)
    print("       GESTIONNAIRE DE TÂCHES")
    print("=" * 36)
    for cle, commande in COMMANDES.items():
        print(f"{cle}. {commande.titre}")
    print("0. Quitter")
    print("=" * 36)


# Gère la boucle d'interaction avec l'utilisateur et l'exécution des commandes.
def executer_menu() -> None:
    while True:
        afficher_menu()
        choix = input("Entrez votre choix : ").strip()

        if choix == "0":
            print("Fermeture du programme.")
            break

        if choix in COMMANDES:
            commande = COMMANDES[choix]
            commande.executer()
        else:
            options = list(COMMANDES.keys()) + ["0"]
            print(f"Choix invalide. Veuillez entrer une option valide ({', '.join(options)}).")


if __name__ == "__main__":
    executer_menu()
