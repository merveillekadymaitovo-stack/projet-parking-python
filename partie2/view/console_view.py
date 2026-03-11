"""
Module console_view
===================

Vue console du système DreamPark (PARTIE 2).
Responsable UNIQUEMENT de l’affichage.
Aucune logique métier.
"""

class ConsoleView:
    """Vue en mode texte pour DreamPark."""

    # -------------------------------------------------------
    # MESSAGES GÉNÉRAUX
    # -------------------------------------------------------

    @staticmethod
    def afficher_message(message: str):
        print(f"\n {message}")

    @staticmethod
    def afficher_erreur(message: str):
        print(f"\n ERREUR : {message}")

    @staticmethod
    def afficher_titre(titre: str):
        print("\n" + "=" * 40)
        print(f"{titre}")
        print("=" * 40)

    # -------------------------------------------------------
    # PANNEAU
    # -------------------------------------------------------

    @staticmethod
    def afficher_panneau(nb_places_libres: int, nb_places_totales: int):
        print("\n🅿  État du parking")
        print(f"Places disponibles : {nb_places_libres}/{nb_places_totales}")

    # -------------------------------------------------------
    # TICKET ENTRÉE
    # -------------------------------------------------------

    @staticmethod
    def afficher_ticket_entree(
        nom_client: str,
        immatriculation: str,
        place_id: str,
        numero_ticket: str
    ):
        print("\n  Ticket d'entrée")
        print(f"Client           : {nom_client}")
        print(f"Immatriculation  : {immatriculation}")
        print(f"Place attribuée  : {place_id}")
        print(f"Numéro ticket    : {numero_ticket}")

    # -------------------------------------------------------
    # TICKET SORTIE
    # -------------------------------------------------------

    @staticmethod
    def afficher_ticket_sortie(
        numero_ticket: str,
        duree: float,
        montant: float
    ):
        print("\n  Ticket de sortie")
        print(f"Numéro ticket : {numero_ticket}")
        print(f"Durée         : {duree:.2f} h")
        print(f"Montant payé  : {montant:.2f} €")

    # -------------------------------------------------------
    # MENU
    # -------------------------------------------------------

    @staticmethod
    def afficher_menu():
        print("\n===  DreamPark ===")
        print("1️  Entrée client")
        print("2️  Sortie client")
        print("3️  Afficher panneau")
        print("4️  Quitter")

    @staticmethod
    def afficher_fin_procedure():
        print("\n Procédure terminée.")
