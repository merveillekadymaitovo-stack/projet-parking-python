"""
Module de test : test_parking
=============================
@auteurs:
    - Kady Merveille MAITOVO
    - annie claudia GACUTI
    
    
Vérifie les fonctionnalités principales du parking (singleton, recherche de place, etc.).
"""

from model.parking import Parking
from model.place import Place
from model.voiture import Voiture


def test_singleton_instance():
    """Cas nominal — Le parking doit être un singleton."""
    # Given / When
    p1 = Parking.instance()
    p2 = Parking.instance()

    # Then
    assert p1 is p2


def test_rechercher_place_disponible():
    """Cas nominal — Une place compatible doit être trouvée."""
    # Given
    parking = Parking.instance()
    place = Place(1, "A", 5.0, 2.0)
    parking.mesPlaces = [place]
    voiture = Voiture("AB-123-CD", 1.8, 4.0)

    # When
    result = parking.rechercher_place(voiture)

    # Then
    assert result == place


def test_rechercher_place_parking_plein():
    """Cas limite — Aucun emplacement libre."""
    # Given
    parking = Parking.instance()
    place = Place(1, "A", 5.0, 2.0)
    place.estLibre = False
    parking.mesPlaces = [place]
    voiture = Voiture("AB-321-EF", 1.8, 4.0)

    # When
    result = parking.rechercher_place(voiture)

    # Then
    assert result is None
