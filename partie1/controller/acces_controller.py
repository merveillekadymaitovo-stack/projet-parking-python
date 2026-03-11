# controller/acces_controller.py
"""Contrôleur principal coordonnant le use case : Se garer."""

class AccesController:
    """
    Coordonne le processus complet :
        1. Capture du véhicule (caméra)
        2. Vérification du client / abonnement
        3. Attribution d'une place (parking_controller)
        4. Création du ticket (borne_controller)
        5. Téléportation du véhicule (teleporter_controller)
        6. Mise à jour du panneau d'affichage
    """

    def __init__(
        self,
        acces,
        camera_controller,
        parking_controller,
        borne_controller,
        panneau_controller,
    ):
        """
        Args:
            acces (Acces): L'accès du modèle contenant caméra, borne, téléporteurs, panneau.
            camera_controller (CameraController)
            parking_controller (ParkingController)
            borne_controller (BorneController)
            panneau_controller (PanneauController)
        """
        self._acces = acces
        self._camera_controller = camera_controller
        self._parking_controller = parking_controller
        self._borne_controller = borne_controller
        self._panneau_controller = panneau_controller

    # ----------------------------------------------------------------------
    #                          USE CASE SE GARER
    # ----------------------------------------------------------------------

    def se_garer(self, client, mode_paiement="CB", services=None):
        """
        Exécute tout le processus de stationnement.
        
        Args:
            client (Client | Abonne)
            mode_paiement (str): "CB" ou "especes"
            services (list[str] ou list[Service]): Services choisis
        
        Returns:
            (Ticket, Place) en cas de succès
            (None, str) en cas d'erreur
        """
        services = services or []

        # 1) Capture du véhicule
        voiture = self._camera_controller.capturer_vehicule()

        # 2) Recherche de place compatible
        place = self._parking_controller.attribuer_place(voiture)
        if place is None:
            return None, "Aucune place compatible disponible"

        # 3) Création du ticket via la borne
        ticket = self._borne_controller.creer_ticket(
            client=client,
            mode_paiement=mode_paiement,
            voiture=voiture,
            services=services
        )

        # Associer la place au ticket
        ticket.place_id = place.id

        # 4) Téléportation du véhicule
        teleporteur = self._acces.obtenir_teleporteur_disponible()

        if teleporteur is None:
            return None, "Aucun téléporteur disponible"

        teleporteur.teleporter_vers(voiture, place)

        # 5) Mise à jour du panneau d'affichage
        places_dispo = self._parking_controller._parking.nb_places_disponibles
        self._panneau_controller.mettre_a_jour(places_dispo)

        return ticket, place
