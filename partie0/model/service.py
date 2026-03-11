"""
Module service
==============
@auteurs:
    - Kady Merveille MAITOVO
    - annie claudia GACUTI
    
    
Ce module définit la classe :class:`Service`, représentant une demande
faite par un client (livraison, entretien, maintenance).

Contexte d’utilisation
----------------------
Un service est créé lorsqu’un client abonné demande une prestation.
Il est lié à une voiture et à une date.

Attributs
---------
dateDemande : str
    Date de la demande.
dateService : str
    Date prévue pour le service.
rapport : str
    Rapport du service effectué.
"""

class Service:
    """Classe représentant une demande de service client dans DreamPark."""

    def __init__(self, dateDemande, dateService, rapport=None):
        """Initialise un service avec les informations de planification."""
        pass
