"""
Module panneau_affichage
=======================

Représente un panneau d'affichage DreamPark (PARTIE 2).
Le panneau affiche le nombre de places disponibles à l'entrée.
"""

class PanneauAffichage:
    """Panneau d'affichage du parking."""

    def __init__(self, id_panneau: str, position: str):
        """
        Args:
            id_panneau (str): Identifiant du panneau
            position (str): Position du panneau (ex: "Accès Principal")
        """
        self._id = id_panneau
        self._position = position
        self._nb_places_affichees = 0

    # -------------------------------------------------------
    # PROPRIÉTÉS
    # -------------------------------------------------------

    @property
    def id(self):
        return self._id

    @property
    def position(self):
        return self._position

    @property
    def nb_places_affichees(self):
        return self._nb_places_affichees

    # -------------------------------------------------------
    # AFFICHAGE
    # -------------------------------------------------------

    def afficher(self, nb_places: int):
        """
        Met à jour l'affichage du panneau.

        Args:
            nb_places (int): Nombre de places disponibles
        """
        self._nb_places_affichees = nb_places
        print(f" Panneau {self._position}: {nb_places} place(s) disponible(s)")

    # -------------------------------------------------------
    # REPRÉSENTATION
    # -------------------------------------------------------

    def __str__(self):
        return f"PanneauAffichage({self._position}, {self._nb_places_affichees} places)"

    def __repr__(self):
        return self.__str__()
