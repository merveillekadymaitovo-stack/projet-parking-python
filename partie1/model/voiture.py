# model/voiture.py
"""Module représentant une voiture dans le système de parking."""

class Voiture:
    """Représente un véhicule avec ses caractéristiques."""
    
    def __init__(self, immatriculation, longueur, hauteur):
        """
        Initialise une voiture.
        
        Args:
            immatriculation (str): Numéro d'immatriculation
            longueur (float): Longueur en mètres
            hauteur (float): Hauteur en mètres
        """
        self._immatriculation = immatriculation
        self._longueur = longueur
        self._hauteur = hauteur
    
    @property
    def immatriculation(self):
        return self._immatriculation
    
    @property
    def longueur(self):
        return self._longueur
    
    @property
    def hauteur(self):
        return self._hauteur
    
    def __str__(self):
        return f"Voiture({self._immatriculation}, L:{self._longueur}m, H:{self._hauteur}m)"
    
    def __repr__(self):
        return self.__str__()