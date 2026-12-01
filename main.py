# Point d'entrée principal du gestionnaire de tâches.

from app import Application


# Initialise, démarre et exécute la boucle principale de l'application.
def main() -> None:
    # 1. Instanciation de l'application
    app = Application()

    # 2. Démarrage de l'application
    app.run()

    # 3. Lancement de la boucle principale d'exécution
    app.loop()

    # 4. Affichage du statut final
    app.status()


if __name__ == "__main__":
    main()
