# Exemple d'implémentation de commande de haut niveau.
# Ce fichier montre comment concevoir une action modulaire avec validation et persistance JSON.
# Ce fichier montre comment concevoir une action modulaire avec validation et retour utilisateur.
# Vous pouvez directement cloné ce fichier et le modifier avec la logique prévu

import sys
from pathlib import Path

# Permet l'exécution directe autonome du script
if __name__ == "__main__" and __package__ is None:
    sys.path.append(str(Path(__file__).parent.parent))

from utils.cli import enregistrer_commande
from utils import stockage


# Exemple d'action de haut niveau : création guidée d'une tâche avec validation et sauvegarde JSON.
def action_ajouter_exemple() -> None:
    print("\n" + "-" * 32)
    print("--- AJOUTER UNE TÂCHE (EXEMPLE) ---") # Modifier avec le nom de la commande
    print("-" * 32)

    ### EXEMPLE CONCRET

    # 1. Saisie et validation du titre
    titre = input("Titre de la tâche : ").strip()
    if not titre:
        print("Erreur : le titre ne peut pas être vide.")
        return

    # 2. Saisie de la description
    description = input("Description : ").strip()

    # 3. Saisie du responsable
    responsable = input("Responsable : ").strip() or "Non assigné"

    # 4. Saisie et validation de la priorité
    print("Priorité : 1. Faible | 2. Moyenne | 3. Élevée")
    choix_priorite = input("Votre choix (1-3) [défaut: 2] : ").strip()
    priorites = {"1": "Faible", "2": "Moyenne", "3": "Élevée"}
    priorite = priorites.get(choix_priorite, "Moyenne")

    # 5. Saisie de la date limite
    date_limite = input("Date limite (ex: 2026-12-13 ou optionnel) : ").strip()

    # 6. Sauvegarde automatique via le wrapper de stockage
    tache = stockage.ajouter_tache(
        titre=titre,
        description=description,
        responsable=responsable,
        priorite=priorite,
        date_limite=date_limite,
        statut="À faire",
    )

    # 7. Confirmation visuelle avec l'identifiant généré
    print("-" * 32)
    print(f"Tâche #{tache['id']} '{tache['titre']}' enregistrée avec succès dans le fichier JSON !")
    print(f"  Description : {tache['description'] if tache['description'] else 'Aucune'}")
    print(f"  Responsable : {tache['responsable']}")
    print(f"  Priorité    : {tache['priorite']}")
    print(f"  Date limite : {tache['date_limite'] if tache['date_limite'] else 'Non définie'}")
    print(f"  Statut      : {tache['statut']}")
    print("-" * 32)


# Enregistre cette commande d'exemple dans le menu principal.
# Peut être importé et appelé pour remplacer l'action de base.
def enregistrer_exemple() -> None:
    enregistrer_commande(
        cle="1",
        titre="Ajouter une tâche (exemple)",
        action=action_ajouter_exemple,
    )


if __name__ == "__main__":
    # Test autonome direct de la commande d'exemple
    print("Test direct de la commande d'exemple :")
    action_ajouter_exemple()
