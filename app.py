import time


class Application:
    ## initialise l'application
    def __init__(self):
        self.running: bool = False
        print("Application initialisée.")

    ## commence l'application
    def run(self):
        if self.running:
            print("L'application est déjà en cours d'exécution.")
            return
        self.running = True
        print("Application démarrée avec succès.")

    ## arrete l'application
    def stop(self):
        if not self.running:
            print("L'application est déjà arrêtée.")
            return
        self.running = False
        print("Application arrêtée avec succès.")

    ## recommence l'application
    def restart(self):
        print("Redémarrage de l'application...")
        self.stop()
        self.run()

    ## boucle de l'application
    def loop(self):
        if not self.running:
            print("L'application n'est pas en cours d'exécution.")
            return
        print("Boucle de l'application démarrée.")
        try:
            while self.running:
                # Boucle active tant que running est vrai
                time.sleep(0.1)
        except KeyboardInterrupt:
            print("\nArrêt demandé par l'utilisateur.")
            self.stop()
        print("Boucle de l'application terminée.")

    ## statut de l'application
    def status(self, running: bool | None = None) -> bool:
        if running is not None:
            self.running = running
        etat = "en cours d'exécution" if self.running else "arrêtée"
        print(f"Statut : L'application est {etat}.")
        return self.running