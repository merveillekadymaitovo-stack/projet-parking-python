# main_view.py
"""
Vue principale du projet DreamPark (MVC : View).
Gère le menu console et appelle les contrôleurs.
"""

from model.acces import Acces
from model.parking import Parking
from model.client import Visiteur, Abonne
from controller.camera_controller import CameraController
from controller.parking_controller import ParkingController
from controller.borne_controller import BorneController
from controller.panneau_controller import PanneauController
from controller.acces_controller import AccesController


class MainView:
    """
    Vue principale affichant un menu et permettant :
    - Se garer
    - Voir l'état du parking
    - Gérer les abonnements
    """

    def __init__(self, console):
        self.console = console

        # INITIALISATION DES MODÈLES
        self.parking = Parking("DreamPark Console")
        self.parking.initialiser_places_defaut()
        self.acces = Acces(1, "Accès Console")

        # INIT CONTROLLERS
        self.ctrl_camera = CameraController(self.acces.camera)
        self.ctrl_parking = ParkingController(self.parking)
        self.ctrl_borne = BorneController(self.acces.borne)
        self.ctrl_panneau = PanneauController(self.acces.panneau)

        self.ctrl_acces = AccesController(
            self.acces,
            self.ctrl_camera,
            self.ctrl_parking,
            self.ctrl_borne,
            self.ctrl_panneau
        )

    # -----------------------------------------------------------------
    # MENU PRINCIPAL
    # -----------------------------------------------------------------
    def afficher_menu_principal(self):
        while True:
            self.console.print_header("MENU PRINCIPAL - DreamPark")

            print("1.  Se garer (Use case complet)")
            print("2.  Créer un abonné")
            print("3.  Voir état du parking")
            print("4.  Voir tous les tickets")
            print("5.  Quitter\n")

            choix = self.console.ask_choice("Votre choix", ["1", "2", "3", "4", "5"])

            if choix == "1":
                self.menu_se_garer()
            elif choix == "2":
                self.creer_abonne()
            elif choix == "3":
                self.console.show_parking_state(self.parking)
            elif choix == "4":
                self.afficher_tickets()
            elif choix == "5":
                self.console.clear()
                print(" Au revoir !")
                return

    # -----------------------------------------------------------------
    # USE CASE : SE GARER
    # -----------------------------------------------------------------
    def menu_se_garer(self):
        self.console.print_header("SE GARER")

        # Type de client
        print("Type de client :")
        print("1. Visiteur")
        print("2. Abonné")
        type_client = self.console.ask_choice("Votre choix", ["1", "2"])

        if type_client == "1":
            # Visiteur
            nom = self.console.ask("Nom du client :", required=True)
            prenom = self.console.ask("Prénom :", required=True)
            tel = self.console.ask("Téléphone :", required=True)
            client = Visiteur(prenom, nom, tel)
        else:
            # Abonné
            numero_abonnement = self.console.ask("Numéro d'abonnement :", required=True)
            # Dans une vraie application, vous chercheriez l'abonné dans une base de données
            nom = self.console.ask("Nom :", required=True)
            prenom = self.console.ask("Prénom :", required=True)
            tel = self.console.ask("Téléphone :", required=True)
            client = Abonne(prenom, nom, tel, numero_abonnement)

        # Services
        print("\nServices disponibles :")
        print(" - livraison")
        print(" - entretien")
        print(" - maintenance")

        rep = self.console.ask("Services souhaités (séparés par virgule, ou vide) :")

        services = [
            s.strip().lower()
            for s in rep.split(",") if s.strip() != ""
        ]

        # Mode de paiement (pour les visiteurs)
        mode_paiement = "CB"  # Par défaut
        if type_client == "1":
            print("\nMode de paiement :")
            print("1. Carte bancaire (CB)")
            print("2. Espèces")
            paiement_choix = self.console.ask_choice("Votre choix", ["1", "2"])
            mode_paiement = "CB" if paiement_choix == "1" else "especes"

        # Lancement du use case
        try:
            if type_client == "1":
                ticket, place = self.ctrl_acces.se_garer(
                    client,
                    mode_paiement=mode_paiement,
                    services=services
                )
            else:
                # Pour les abonnés, pas besoin de mode_paiement
                ticket, place = self.ctrl_acces.se_garer(
                    client,
                    services=services
                )

            if ticket is None:
                self.console.print_block(f" Erreur : {place}")
                self.console.pause()
                return

            # Affichage du résultat
            self.console.print_header("RÉSULTAT")
            print(" Stationnement réussi !\n")
            
            # Affichage manuel du ticket (pour éviter l'erreur)
            self.afficher_ticket_manuel(ticket)
            self.console.show_place(place)
            
            print(f"\n Places restantes : {self.parking.nb_places_disponibles}")
            print(f" Panneau : {self.acces.panneau.nb_places_affichees} places affichées")

        except Exception as e:
            self.console.print_block(f" Erreur lors du stationnement : {e}")
        
        self.console.pause()

    def afficher_ticket_manuel(self, ticket):
        """Affiche manuellement un ticket pour éviter l'erreur .code"""
        print("\n=== TICKET ===")
        print(f"Numéro : {ticket.numero}")
        print(f"Date/heure : {ticket.date_heure.strftime('%d/%m/%Y %H:%M')}")
        print(f"Immatriculation : {ticket.immatriculation}")
        print(f"Type client : {ticket.type_client}")
        print(f"Mode paiement : {ticket.mode_paiement}")
        if ticket.place_id:
            print(f"Place : {ticket.place_id}")
        
        # CORRECTION : Les services sont des strings
        if ticket.services:
            services_str = ", ".join(ticket.services)
            print(f"Services : {services_str}")
        else:
            print("Services : aucun")

    # -----------------------------------------------------------------
    # CRÉATION D'ABONNÉ
    # -----------------------------------------------------------------
    def creer_abonne(self):
        self.console.print_header("CRÉATION D'UN ABONNÉ")
        
        nom = self.console.ask("Nom :", required=True)
        prenom = self.console.ask("Prénom :", required=True)
        tel = self.console.ask("Téléphone :", required=True)
        
        print("\nType d'abonnement :")
        print("1. Standard")
        print("2. Premium")
        print("3. VIP")
        type_abonnement = self.console.ask_choice("Votre choix", ["1", "2", "3"])
        
        type_map = {"1": "standard", "2": "premium", "3": "vip"}
        type_abonnement = type_map[type_abonnement]
        
        # Générer un numéro d'abonnement
        from datetime import datetime
        numero = f"ABN{datetime.now().strftime('%Y%m%d%H%M%S')}"
        
        # Créer l'abonné
        abonne = Abonne(prenom, nom, tel, numero)
        
        print(f"\n Abonné créé avec succès !")
        print(f"Numéro d'abonnement : {numero}")
        print(f"Type : {type_abonnement}")
        
        self.console.pause()

    # -----------------------------------------------------------------
    # AFFICHAGE DES TICKETS
    # -----------------------------------------------------------------
    def afficher_tickets(self):
        self.console.print_header("TICKETS ÉMIS")
        
        # Dans une vraie application, vous auriez un système de persistance
        # Pour l'exemple, on va simplement montrer l'état actuel
        print("Fonctionnalité à implémenter : système de persistance des tickets")
        print("\nPour l'instant, vous pouvez voir les tickets dans la console")
        print("après chaque stationnement réussi.")
        
        self.console.pause()


# Point d'entrée principal
if __name__ == "__main__":
    # Vous avez besoin d'une classe Console pour faire fonctionner ceci
    # Si vous n'avez pas de Console, utilisez cette version simplifiée :
    
    class ConsoleSimple:
        """Version simplifiée de Console pour tester"""
        def __init__(self):
            pass
            
        def clear(self):
            import os
            os.system('cls' if os.name == 'nt' else 'clear')
            
        def print_header(self, title):
            self.clear()
            print("=" * 50)
            print(f"   {title}")
            print("=" * 50)
            print()
            
        def ask(self, prompt, required=False):
            while True:
                response = input(prompt + " ")
                if not required or response.strip():
                    return response.strip()
                print("  Ce champ est obligatoire")
                
        def ask_choice(self, prompt, choices):
            while True:
                response = input(f"{prompt} [{'/'.join(choices)}] : ")
                if response in choices:
                    return response
                print(f"  Choix invalide. Options : {', '.join(choices)}")
                
        def print_block(self, message):
            print("\n" + "=" * 50)
            print(message)
            print("=" * 50 + "\n")
            
        def pause(self):
            input("\nAppuyez sur Entrée pour continuer...")
            
        def show_parking_state(self, parking):
            print(f"\nParking : {parking.nom}")
            print(f"Places totales : {len(parking.places)}")
            print(f"Places disponibles : {parking.nb_places_disponibles}")
            print(f"Places occupées : {len(parking.places) - parking.nb_places_disponibles}")
            
        def show_place(self, place):
            print(f"\n=== PLACE ===")
            print(f"ID : {place.id}")
            print(f"Numéro : {place.numero}")
            print(f"Niveau : {place.niveau}")
            print(f"Dimensions : {place.longueur}m x {place.largeur}m")
            print(f"État : {'Occupée' if place.occupee else 'Libre'}")
    
    # Lancer l'application
    console = ConsoleSimple()
    view = MainView(console)