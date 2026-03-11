# menu_view.py
"""
Menu console principal du projet DreamPark.
Permet d'interagir avec les contrôleurs et de tester le use case “se garer”.
"""

from model.acces import Acces
from model.parking import Parking
from model.client import Visiteur, Abonne
from model.service import SERVICES_DISPONIBLES

from controller.camera_controller import CameraController
from controller.parking_controller import ParkingController
from controller.borne_controller import BorneController
from controller.panneau_controller import PanneauController
from controller.acces_controller import AccesController


def afficher_services():
    print("\n--- Services disponibles ---")
    for code, service in SERVICES_DISPONIBLES.items():
        print(f" - {code} → {service.nom} ({service.tarif}€)")
    print("-----------------------------\n")


def demander_services():
    services = []
    afficher_services()

    choix = input("Ajouter des services ? (o/n) : ").lower()

    if choix != "o":
        return []

    while True:
        code = input("Entrer un code service (ou 'stop') : ").lower()
        if code == "stop":
            break

        if code in SERVICES_DISPONIBLES:
            services.append(code)
            print(f"✔ Service ajouté : {code}")
        else:
            print(" Service inconnu.")

    return services


def choisir_client():
    print("\n--- Type de client ---")
    print("1. Visiteur")
    print("2. Abonné")
    print("-----------------------")

    choix = input("Choisir (1/2) : ")

    if choix == "1":
        nom = input("Nom : ")
        prenom = input("Prénom : ")
        tel = input("Téléphone : ")
        return Visiteur(nom, prenom, tel)

    elif choix == "2":
        nom = input("Nom : ")
        prenom = input("Prénom : ")
        tel = input("Téléphone : ")
        numero = input("Numéro d'abonnement (ex : ABN123) : ")
        return Abonne(nom, prenom, tel, numero)

    else:
        print("Choix invalide, visiteur sélectionné.")
        return Visiteur("Anonyme", "", "")


def main():
    print("\n===============================")
    print("         DREAMPARK - MENU")
    print("===============================\n")

    # ---------------------------------------------------------------
    # INITIALISATION DU PARKING
    # ---------------------------------------------------------------
    parking = Parking("DreamPark")
    parking.initialiser_places_defaut()

    acces = Acces(1, "Accès Principal")

    # Contrôleurs
    camera_ctrl = CameraController(acces.camera)
    parking_ctrl = ParkingController(parking)
    borne_ctrl = BorneController(acces.borne)
    panneau_ctrl = PanneauController(acces.panneau)

    acces_ctrl = AccesController(
        acces,
        camera_ctrl,
        parking_ctrl,
        borne_ctrl,
        panneau_ctrl
    )

    # ---------------------------------------------------------------
    # BOUCLE MENU
    # ---------------------------------------------------------------
    while True:
        print("\n--- Menu Principal ---")
        print("1. Se garer")
        print("2. Afficher état du parking")
        print("3. Quitter")
        print("-----------------------")

        choix = input("Votre choix : ")

        # -----------------------------------------------------------
        # 1. SE GARER
        # -----------------------------------------------------------
        if choix == "1":
            print("\n--- Processus : Se garer ---\n")

            client = choisir_client()
            services = demander_services()

            mode_paiement = input("Mode de paiement (CB/especes) : ").lower()
            if mode_paiement not in ("cb", "especes"):
                mode_paiement = "CB"

            print("\n[INFO] Traitement en cours...\n")

            ticket, place = acces_ctrl.se_garer(
                client,
                mode_paiement=mode_paiement,
                services=services
            )

            if ticket is None:
                print(f" Impossible de se garer : {place}\n")
            else:
                print("\n=== ✔ STATIONNEMENT RÉUSSI ===")
                print(f"Client : {client}")
                print(f"Ticket : {ticket.numero}")
                print(f"Immatriculation : {ticket.immatriculation}")
                print(f"Place : {place.id} (n°{place.numero}, niveau {place.niveau})")
                print(f"Services : {[s.nom for s in ticket.services]}")
                print(f"Places restantes : {parking.nb_places_disponibles}")
                print("==============================\n")

        # -----------------------------------------------------------
        # 2. AFFICHER ÉTAT DU PARKING
        # -----------------------------------------------------------
        elif choix == "2":
            print("\n=== État du Parking ===")
            print(parking)
            for place in parking.places[:10]:
                statut = "Occupée" if place.occupee else "Libre"
                print(f" - {place.id} ({statut})")
            print("... (affichage limité)")
            print("========================\n")

        # -----------------------------------------------------------
        # 3. QUITTER
        # -----------------------------------------------------------
        elif choix == "3":
            print("\nMerci d’avoir utilisé DreamPark ! \n")
            break

        else:
            print(" Choix invalide.")


if __name__ == "__main__":
    main()
