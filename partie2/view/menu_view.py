# view/menu_view.py
"""
Module menu_view
================

Menu principal du système DreamPark (PARTIE 2).
La vue ne contient AUCUNE logique métier.
"""

from view.console_view import ConsoleView


class MenuView:
    """Menu principal du système DreamPark."""

    def __init__(self, acces_controller, sortie_controller, panneau_controller):
        self.acces_controller = acces_controller
        self.sortie_controller = sortie_controller
        self.panneau_controller = panneau_controller

    # -------------------------------------------------------
    # MENU PRINCIPAL
    # -------------------------------------------------------

    def afficher_menu(self):
        while True:
            ConsoleView.afficher_menu()
            choix = input("\n➡️  Votre choix : ")

            if choix == "1":
                self.entree_client()
            elif choix == "2":
                self.sortie_client()
            elif choix == "3":
                self.afficher_panneau()
            elif choix == "4":
                ConsoleView.afficher_message(
                    "Au revoir ! Merci d’avoir utilisé DreamPark."
                )
                break
            else:
                ConsoleView.afficher_erreur("Choix invalide")

    # -------------------------------------------------------
    # ENTRÉE
    # -------------------------------------------------------

    def entree_client(self):
        ConsoleView.afficher_message("Procédure d’entrée")

        nom = input("Nom du client : ")
        adresse = input("Adresse : ")
        immatriculation = input("Immatriculation : ")
        longueur = float(input("Longueur du véhicule (m) : "))
        hauteur = float(input("Hauteur du véhicule (m) : "))

        resultat = self.acces_controller.procedure_entree(
            nom=nom,
            adresse=adresse,
            immatriculation=immatriculation,
            longueur=longueur,
            hauteur=hauteur
        )

        if isinstance(resultat, str):
            ConsoleView.afficher_erreur(resultat)
        else:
            ConsoleView.afficher_ticket_entree(
                nom_client=nom,
                immatriculation=immatriculation,
                place_id=resultat["place_id"],
                numero_ticket=resultat["ticket_numero"]
            )

    # -------------------------------------------------------
    # SORTIE
    # -------------------------------------------------------

    def sortie_client(self):
        ConsoleView.afficher_message("Procédure de sortie")

        immatriculation = input("Immatriculation du véhicule : ")

        resultat = self.sortie_controller.procedure_sortie(immatriculation)

        if isinstance(resultat, str):
            ConsoleView.afficher_erreur(resultat)
        else:
            ConsoleView.afficher_ticket_sortie(
                numero_ticket=resultat["ticket_numero"],
                duree=resultat["duree"],
                montant=resultat["montant"]
            )

        self.afficher_panneau()

    # -------------------------------------------------------
    # PANNEAU
    # -------------------------------------------------------

    def afficher_panneau(self):
        nb_libres, nb_total = self.panneau_controller.get_places()
        ConsoleView.afficher_panneau(nb_libres, nb_total)
