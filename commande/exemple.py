# Exemple d'implémentation de commande de haut niveau.
# Ce fichier montre comment concevoir une action modulaire avec validation et retour utilisateur.
# Vous pouvez directement cloné ce fichier et le modifier avec la logique prévu

try:
    from commande.cli import enregistrer_commande
except ModuleNotFoundError:
    from cli import enregistrer_commande


# Exemple d'action de haut niveau : création guidée d'une tâche avec validation.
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

    # 5. Confirmation de l'enregistrement
    print("-" * 32)
    print(f"Tâche '{titre}' créée avec succès !")
    print(f"  Description : {description if description else 'Aucune'}")
    print(f"  Responsable : {responsable}")
    print(f"  Priorité    : {priorite}")
    print(f"  Statut      : À faire")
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
