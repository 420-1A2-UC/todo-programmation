"""Point d'entrée principal de l'application."""

from app import Application


if __name__ == "__main__":
    # 1. Instanciation de l'application
    app = Application()

    # 2. Démarrage de l'application
    app.run()

    # 3. Lancement de la boucle principale d'exécution
    app.loop()

    # 4. Affichage du statut final
    app.status()
