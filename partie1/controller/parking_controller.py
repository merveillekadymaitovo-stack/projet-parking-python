# controller/parking_controller.py
"""Contrôleur gérant l’attribution des places de parking."""

class ParkingController:
    """
    Controller du parking pour :
        - Vérifier les compatibilités
        - Trouver une place disponible
        - Atribuer la place dans le modèle Parking
    """

    def __init__(self, parking):
        """
        Args:
            parking (Parking): Instance du modèle Parking
        """
        self._parking = parking

    # ----------------------------------------------------------------------
    #                     RECHERCHE D’UNE PLACE
    # ----------------------------------------------------------------------

    def trouver_place_compatible(self, voiture):
        """
        Recherche la première place compatible disponible.
        
        Args:
            voiture (Voiture)

        Returns:
            Place | None
        """
        # Si le parking est déjà plein
        if self._parking.est_plein():
            return None

        # Recherche d'une place disponible + compatible
        for place in self._parking.places:
            if place.est_disponible() and place.est_compatible(voiture):
                return place

        return None

    # ----------------------------------------------------------------------
    #                     ATTRIBUTION D’UNE PLACE
    # ----------------------------------------------------------------------

    def attribuer_place(self, voiture):
        """
        Trouve une place compatible et demande au modèle de l'occuper.

        Args:
            voiture (Voiture)

        Returns:
            Place | None
        """
        place = self.trouver_place_compatible(voiture)

        if place is None:
            return None

        # Appelle le modèle (qui gère disponibilité + occupation)
        self._parking.garer_voiture(voiture, place)

        return place

    # ----------------------------------------------------------------------
    #                     INFORMATIONS SUR LE PARKING
    # ----------------------------------------------------------------------

    def get_nb_places_dispo(self):
        """Retourne le nombre de places disponibles."""
        return self._parking.nb_places_disponibles

    def get_places(self):
        """Retourne la liste des places."""
        return self._parking.places
