# controller/teleporteur_controller.py
"""Contrôleur gérant les opérations de téléportation des véhicules."""

class TeleporteurController:
    """
    Controller pour gérer l'utilisation des téléporteurs :
        - trouver un téléporteur disponible
        - téléporter une voiture vers une place
        - téléporter une voiture depuis une place (future partie)
    """

    def __init__(self, teleporteurs):
        """
        Args:
            teleporteurs (list[Teleporteur]): Liste de téléporteurs disponibles.
        """
        self._teleporteurs = teleporteurs

    # ----------------------------------------------------------------------
    #                       SÉLECTION DU TÉLÉPORTEUR
    # ----------------------------------------------------------------------

    def get_teleporteur_disponible(self):
        """
        Retourne un téléporteur inactif parmi ceux disponibles.

        Returns:
            Teleporteur | None
        """
        for t in self._teleporteurs:
            if not t.actif:
                return t
        return None

    # ----------------------------------------------------------------------
    #       TÉLÉPORTATION VERS UNE PLACE (use case se garer)
    # ----------------------------------------------------------------------

    def teleporter_vers_place(self, voiture, place):
        """
        Téléporte un véhicule vers une place.

        Args:
            voiture (Voiture)
            place (Place)

        Returns:
            bool: True si la téléportation a réussi
        """
        teleporteur = self.get_teleporteur_disponible()
        if teleporteur is None:
            return False

        return teleporteur.teleporter_vers(voiture, place)

    # ----------------------------------------------------------------------
    #       TÉLÉPORTATION DEPUIS UNE PLACE (use case: reprendre véhicule)
    # ----------------------------------------------------------------------

    def teleporter_depuis_place(self, place):
        """
        Téléporte un véhicule depuis une place (pour future partie).

        Args:
            place (Place)

        Returns:
            bool
        """
        teleporteur = self.get_teleporteur_disponible()
        if teleporteur is None:
            return False

        return teleporteur.teleporter_depuis(place)
