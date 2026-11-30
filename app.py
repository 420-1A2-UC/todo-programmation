import time


class Application:

    def __init__(self) -> None:
        self.running: bool = False
        print("Application initialisée.")

    def run(self) -> None:
        #Démare l'application
        if self.running:
            print("L'application est déjà en cours d'exécution.")
            return

        self.running = True
        print("Application démarrée avec succès.")

    def stop(self) -> None:
        #Arrête l'application
        if not self.running:
            print("L'application est déjà arrêtée.")
            return

        self.running = False
        print("Application arrêtée avec succès.")

    def restart(self) -> None:
        #Recommance l'application
        print("Redémarrage de l'application...")
        self.stop()
        self.run()

    def loop(self) -> None:
        #Éxécute la boucle
        if not self.running:
            print("L'application n'est pas en cours d'exécution.")
            return

        print("Boucle de l'application démarrée.")
        try:
            while self.running:
                # Pause courte pour libérer les ressources processeur
                time.sleep(0.1)
        except KeyboardInterrupt:
            print("\nArrêt demandé par l'utilisateur.")
            self.stop()

        print("Boucle de l'application terminée.")

    def status(self, running: bool | None = None) -> bool:
        #Peut demandé le status ou le modifier

        #Si sans argument, retourne le status actuel

        #Sinon, modifie le status, avec l'argument donné
        if running is not None:
            self.running = running

        etat = "en cours d'exécution" if self.running else "arrêtée"
        print(f"Statut : L'application est {etat}.")
        return self.running
