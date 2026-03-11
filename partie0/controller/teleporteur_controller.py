"""
Module teleporteur_controller
=============================
@auteurs:
    - Kady Merveille MAITOVO
    - annie claudia GACUTI
    
    
Ce module définit la classe :class:`TeleporteurController`, représentant
les téléporteurs du parking DreamPark.

Contexte d’utilisation
----------------------
Les téléporteurs permettent :
    - de garer une voiture sur une place attribuée,
    - de restituer une voiture au client lors de la sortie,
    - de gérer les cas particuliers des super abonnés (priorité).

Attributs
---------
parking : Parking
    Instance du parking.
place : Place
    Place attribuée au client.
voiture : Voiture
    Voiture à téléporter.

Méthodes
--------
teleporter_voiture(voiture, place) -> str
    Téléporte une voiture vers une place donnée.
teleporter_voiture_super_abonne(voiture) -> str
    Téléporte une voiture prioritairement pour un super abonné.

Exemple
-------
>>> tel = TeleporteurController(parking)
>>> tel.teleporter_voiture(voiture, place)
"Voiture AB-123-CD téléportée vers la place B5"
"""

class TeleporteurController:
    """Contrôleur de gestion des téléporteurs DreamPark."""

    def __init__(self, parking):
        """Initialise un téléporteur avec le parking associé."""
        pass

    def teleporter_voiture(self, voiture, place):
        """Téléporte une voiture vers une place donnée."""
        pass

    def teleporter_voiture_super_abonne(self, voiture):
        """Téléporte une voiture prioritairement pour un super abonné."""
        pass
