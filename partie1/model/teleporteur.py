# model/teleporteur.py
"""Module représentant un téléporteur."""

import time

class Teleporteur:
    """Gère le téléportage des véhicules."""
    
    def __init__(self, id_teleporteur):
        """
        Initialise un téléporteur.
        
        Args:
            id_teleporteur (str): Identifiant du téléporteur
        """
        self._id = id_teleporteur
        self._actif = False
    
    @property
    def id(self):
        return self._id
    
    @property
    def actif(self):
        return self._actif
    
    def teleporter_vers(self, voiture, place):
        """
        Téléporte une voiture vers une place.
        
        Args:
            voiture (Voiture): La voiture à téléporter
            place (Place): La place de destination
            
        Returns:
            bool: True si succès
        """
        self._actif = True
        
        # Simulation du téléportage
        print(f" Téléportation de {voiture.immatriculation} vers place {place.numero}...")
        time.sleep(1)  # Simulation du temps de téléportation
        
        self._actif = False
        return True
    
    def teleporter_depuis(self, place):
        """
        Téléporte une voiture depuis une place vers la sortie.
        
        Args:
            place (Place): La place d'origine
            
        Returns:
            bool: True si succès
        """
        self._actif = True
        
        # Simulation du téléportage retour
        if place.voiture:
            print(f" Téléportation de {place.voiture.immatriculation} vers la sortie...")
            time.sleep(1)
        
        self._actif = False
        return True
    
    def __str__(self):
        statut = "Actif" if self._actif else "Inactif"
        return f"Teleporteur({self._id}, {statut})"