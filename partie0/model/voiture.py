"""
Module voiture
==============
@auteurs:
    - Kady Merveille MAITOVO
    - annie claudia GACUTI
    
    
Ce module définit la classe :class:`Voiture`, représentant un véhicule
garé dans **DreamPark**.

Contexte d’utilisation
----------------------
Une voiture est caractérisée par :
    - son immatriculation unique,
    - ses dimensions (hauteur, longueur),
    - son état (dans le parking ou non).

La voiture est associée à un client et occupe une place précise
dans le parking. Ses dimensions servent à vérifier la compatibilité
avec une place donnée.

Attributs
---------
immatriculation : str
    Numéro d’immatriculation.
hauteur : float
    Hauteur du véhicule.
longueur : float
    Longueur du véhicule.
estDansParking : bool
    Indique si la voiture est garée.

Exemple
-------
>>> v = Voiture("AB-123-CD", 1.8, 4.0)
>>> v.estDansParking
False
"""

class Voiture:
    """Classe représentant un véhicule appartenant à un client DreamPark."""

    def __init__(self, immatriculation, hauteur, longueur):
        """Initialise une voiture avec son immatriculation et ses dimensions."""
        pass
