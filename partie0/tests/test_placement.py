"""
Module de test : test_placement
===============================
@auteurs:
    - Kady Merveille MAITOVO
    - annie claudia GACUTI
    
    
Vérifie la création et la libération des placements.
"""

from model.placement import Placement
from model.voiture import Voiture
from model.place import Place


def test_creation_placement():
    """Cas nominal — Création d’un placement valide."""
    # Given:une voiture et une place 
    voiture = Voiture("AB-123-CD", 1.8, 4.0)
    place = Place(1, "A", 5.0, 2.0)

    # When: on crée un placement
    placement = Placement(voiture, place, "2025-11-27", None)

    # Then: les attributs sont corrects
    assert placement.voiture == voiture
    assert placement.place == place


def test_partir_place():
    """Cas limite — Libération d’une place occupée."""
    # Given: un placement actif 
    voiture = Voiture("AB-123-CD", 1.8, 4.0)
    place = Place(1, "A", 5.0, 2.0)
    placement = Placement(voiture, place, "2025-11-27", None)

    # When:la voiture quitte la place
    placement.partir_place()

    # Then: la place est libérée
    assert place.estLibre is True
