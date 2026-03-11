"""
Module teleporteur_controller
=============================

Contrôleur chargé de piloter le téléporteur du parking DreamPark.
"""

from model.teleporteur import Teleporteur


class TeleporteurController:
    """Contrôleur du téléporteur DreamPark."""

    def __init__(self, teleporteur: Teleporteur):
        self.teleporteur = teleporteur

    # --------------------------------------------------
    # TÉLÉPORTATION
    # --------------------------------------------------

    def teleporter(self, voiture, place):
        """
        Simule la téléportation d’un véhicule vers une place.

        IMPORTANT :
        La place est déjà occupée par affecter_place() dans Parking.
        Donc on NE vérifie PAS place.occupee ici.
        """

        #  Pas de vérification de place.occupee
        #  Pas de logique métier
        #  Le téléporteur ne fait que simuler le déplacement
        return self.teleporteur.teleporter_voiture(voiture, place)

    def __str__(self):
        return "TeleporteurController"
