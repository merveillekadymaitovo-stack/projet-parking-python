"""
Module panneau_controller
=========================

Contrôleur du panneau d’affichage du parking DreamPark (PARTIE 2).

Rôle :
- Interroger le modèle Parking
- Fournir l’état des places disponibles
- Ne contenir aucune logique métier
"""

from model.parking import Parking


class PanneauController:
    """Contrôleur du panneau d’affichage."""

    def __init__(self, parking: Parking):
        self._parking = parking

    # --------------------------------------------------
    # USE CASE : AFFICHAGE DES PLACES
    # --------------------------------------------------

    def get_places(self) -> tuple[int, int]:
        """
        Retourne le nombre de places disponibles et totales.

        Returns
        -------
        (int, int)
            (places_libres, places_totales)
        """
        libres = self._parking.nb_places_disponibles
        total = self._parking.nb_places_totales
        return libres, total

    # --------------------------------------------------
    # REPRÉSENTATION
    # --------------------------------------------------

    def __str__(self):
        return "PanneauController"
