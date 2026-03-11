# model/panneau_affichage.py
"""Module représentant un panneau d'affichage."""

class PanneauAffichage:
    """Gère l'affichage du nombre de places disponibles."""
    
    def __init__(self, id_panneau, position):
        """
        Initialise un panneau d'affichage.
        
        Args:
            id_panneau (str): Identifiant du panneau
            position (str): Position du panneau (ex: "Accès 1")
        """
        self._id = id_panneau
        self._position = position
        self._nb_places_affichees = 0
    
    @property
    def id(self):
        return self._id
    
    @property
    def position(self):
        return self._position
    
    @property
    def nb_places_affichees(self):
        return self._nb_places_affichees
    
    def afficher(self, nb_places):
        """
        Met à jour l'affichage du nombre de places.
        
        Args:
            nb_places (int): Nombre de places disponibles
        """
        self._nb_places_affichees = nb_places
        print(f" Panneau {self._position}: {nb_places} place(s) disponible(s)")
    
    def __str__(self):
        return f"PanneauAffichage({self._position}: {self._nb_places_affichees} places)"