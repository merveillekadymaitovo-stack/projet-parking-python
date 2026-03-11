# model/__init__.py
"""
Package des modèles du projet DreamPark.

Ce module centralise tous les modèles disponibles :
 - Voiture
 - Place
 - Parking
 - Client, Visiteur, Abonne
 - Ticket
 - Service et SERVICES_DISPONIBLES
 - Contrat
 - Abonnement
 - Acces + Ses sous-modèles : Camera, Borne, Teleporteur, PanneauAffichage
"""

from .voiture import Voiture
from .place import Place
from .parking import Parking
from .ticket import Ticket
from .client import Client, Visiteur, Abonne
from .service import Service, SERVICES_DISPONIBLES
from .contrat import Contrat
from .abonnement import Abonnement
from .camera import Camera
from .borne import Borne
from .teleporteur import Teleporteur
from .panneau_affichage import PanneauAffichage
from .acces import Acces

__all__ = [
    "Voiture",
    "Place",
    "Parking",
    "Ticket",
    "Client",
    "Visiteur",
    "Abonne",
    "Service",
    "SERVICES_DISPONIBLES",
    "Contrat",
    "Abonnement",
    "Camera",
    "Borne",
    "Teleporteur",
    "PanneauAffichage",
    "Acces",
]
