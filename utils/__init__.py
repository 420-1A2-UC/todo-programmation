# Module utilitaire contenant les outils de gestion de l'interface CLI et de stockage JSON.

from utils.cli import (
    COMMANDES,
    Commande,
    afficher_menu,
    enregistrer_commande,
    executer_menu,
)
from utils.stockage import (
    ajouter_tache,
    charger_taches,
    generer_prochain_id,
    modifier_statut,
    modifier_tache,
    obtenir_resume,
    rechercher_taches,
    sauvegarder_taches,
    supprimer_tache,
    trier_taches,
    trouver_tache_par_id,
)

__all__ = [
    "COMMANDES",
    "Commande",
    "afficher_menu",
    "enregistrer_commande",
    "executer_menu",
    "ajouter_tache",
    "charger_taches",
    "generer_prochain_id",
    "modifier_statut",
    "modifier_tache",
    "obtenir_resume",
    "rechercher_taches",
    "sauvegarder_taches",
    "supprimer_tache",
    "trier_taches",
    "trouver_tache_par_id",
]
