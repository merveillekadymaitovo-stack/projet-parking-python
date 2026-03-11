# partie1/main.py
"""
Main officiel de la PARTIE 1 du projet DreamPark.
Ce script exécute un scénario simple :
    - Initialisation du parking
    - Initialisation d’un accès
    - Capture véhicule via caméra
    - Attribution place
    - Téléportation
    - Génération du ticket
    - Mise à jour du panneau d'affichage
"""

from model.acces import Acces
from model.parking import Parking
from model.client import Visiteur

from controller.camera_controller import CameraController
from controller.parking_controller import ParkingController
from controller.borne_controller import BorneController
from controller.panneau_controller import PanneauController
from controller.acces_controller import AccesController


def main():
    print("\n====================")
    print("   PARTIE 1 - MAIN  ")
    print("====================\n")

    # -----------------------------------------------------------
    # 1. INITIALISATION DU PARKING
    # -----------------------------------------------------------
    parking = Parking("DreamPark")
    parking.initialiser_places_defaut()

    print(f"[INFO] Parking initialisé : {parking.nb_places_disponibles} places disponibles.\n")

    # -----------------------------------------------------------
    # 2. INITIALISATION D’UN ACCÈS
    # -----------------------------------------------------------
    acces = Acces(1, "Accès Principal")

    # -----------------------------------------------------------
    # 3. INITIALISATION DES CONTRÔLEURS MVC
    # -----------------------------------------------------------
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

    # -----------------------------------------------------------
    # 4. CLIENT (Visiteur simple en PARTIE 1)
    # -----------------------------------------------------------
    client = Visiteur("Jean", "Dupont", "0612345678")
    print(f"[INFO] Nouveau client : {client}\n")

    # -----------------------------------------------------------
    # 5. USE CASE : SE GARER
    # -----------------------------------------------------------
    ticket, place = acces_ctrl.se_garer(
        client,
        mode_paiement="CB",
        services=[]   # PARTIE 1 : aucun service optionnel
    )

    if ticket is None:
        print(f"[ERREUR] {place}")
        return

    # -----------------------------------------------------------
    # 6. RÉSULTATS
    # -----------------------------------------------------------
    print("=== RÉCAPITULATIF PARTIE 1 ===")
    print(f"Client : {client}")
    print(f"Ticket : {ticket.numero}")
    print(f"Immatriculation : {ticket.immatriculation}")
    print(f"Place attribuée : {place.id} (n°{place.numero}, niveau {place.niveau})")
    print(f"Places restantes : {parking.nb_places_disponibles}")
    print(f"Panneau : {acces.panneau.nb_places_affichees} places affichées")
    print("==============================\n")

    print(" La Partie 1 fonctionne correctement !")


if __name__ == "__main__":
    main()
