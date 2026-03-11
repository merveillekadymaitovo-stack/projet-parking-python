# model/camera.py
"""Module représentant une caméra de détection."""

import random

class Camera:
    """Gère la capture des informations d'un véhicule."""
    
    def __init__(self, id_camera):
        """
        Initialise une caméra.
        
        Args:
            id_camera (str): Identifiant de la caméra
        """
        self._id = id_camera
    
    @property
    def id(self):
        return self._id
    
    def prendre_photo(self):
        """Simule la prise de photo."""
        return True
    
    def capturer_infos_vehicule(self):
        """
        Capture les informations du véhicule.
        Simulation avec génération aléatoire.
        
        Returns:
            dict: Informations du véhicule (immatriculation, longueur, hauteur)
        """
        from model.voiture import Voiture
        
        # Simulation de la capture
        immatriculation = self._generer_immatriculation()
        longueur = round(random.uniform(3.5, 5.5), 2)
        hauteur = round(random.uniform(1.4, 2.3), 2)
        
        return Voiture(immatriculation, longueur, hauteur)
    
    def _generer_immatriculation(self):
        """Génère une immatriculation aléatoire (format français)."""
        lettres1 = ''.join(random.choices('ABCDEFGHIJKLMNOPQRSTUVWXYZ', k=2))
        chiffres = ''.join(random.choices('0123456789', k=3))
        lettres2 = ''.join(random.choices('ABCDEFGHIJKLMNOPQRSTUVWXYZ', k=2))
        return f"{lettres1}-{chiffres}-{lettres2}"
    
    def __str__(self):
        return f"Camera({self._id})"