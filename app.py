# Module principal définissant la classe Application et la gestion de son cycle de vie.

from commande.cli import executer_menu


# Gère le cycle de vie et l'exécution de l'application.
class Application:

    # Initialise une nouvelle instance de l'application.
    def __init__(self) -> None:
        self.running: bool = False
        print("Application initialisée.")

    # Démarre l'application si elle n'est pas déjà active.
    def run(self) -> None:
        if self.running:
            print("L'application est déjà en cours d'exécution.")
            return

        self.running = True
        print("Application démarrée avec succès.")

    # Arrête l'application si elle est en cours d'exécution.
    def stop(self) -> None:
        if not self.running:
            print("L'application est déjà arrêtée.")
            return

        self.running = False
        print("Application arrêtée avec succès.")

    # Redémarre l'application en arrêtant puis relançant son exécution.
    def restart(self) -> None:
        print("Redémarrage de l'application...")
        self.stop()
        self.run()

    # Lance la boucle principale et l'interface utilisateur.
    def loop(self) -> None:
        if not self.running:
            print("L'application n'est pas en cours d'exécution.")
            return

        print("Boucle de l'application démarrée.")
        try:
            executer_menu()
        except KeyboardInterrupt:
            print("\nArrêt demandé par l'utilisateur.")
        finally:
            self.stop()

        print("Boucle de l'application terminée.")

    # Affiche et retourne l'état actuel de l'application.
    def status(self, running: bool | None = None) -> bool:
        if running is not None:
            self.running = running

        etat = "en cours d'exécution" if self.running else "arrêtée"
        print(f"Statut : L'application est {etat}.")
        return self.running
