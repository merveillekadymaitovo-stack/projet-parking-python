"""
Module placement
================

Gère la logique d’attribution des places de parking.
Ce module ne fait ni affichage, ni téléportation.
Il respecte strictement l’architecture MVC.
"""

from model.parking import Parking


class Placement:
    """
    Service de placement des véhicules dans le parking DreamPark.
    """

    def __init__(self, parking: Parking):
        """
        Initialise le service de placement.

        Args:
            parking (Parking): Instance du parking
        """
        self._parking = parking

    def trouver_place(self, voiture, client=None):
        """
        Trouve une place compatible pour un véhicule.

        Règles :
        - Le véhicule doit être compatible (dimensions)
        - La place doit être libre
        - PRIORITÉ aux abonnés avec place garantie (PARTIE 2)

        Args:
            voiture (Voiture)
            client (Client | None)

        Returns:
            Place | None
        """

        # --------------------------------------------------
        # PRIORITÉ ABONNÉ (premium / vip)
        # --------------------------------------------------
        if client and client.est_abonne():
            abonnement = getattr(client, "abonnement", None)

            if abonnement and abonnement.a_place_garantie():
                for place in self._parking.places:
                    if place.est_compatible(voiture):
                        return place

        # --------------------------------------------------
        # CAS GÉNÉRAL
        # --------------------------------------------------
        for place in self._parking.places:
            if place.est_disponible() and place.est_compatible(voiture):
                return place

        return None
