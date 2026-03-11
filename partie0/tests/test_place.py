"""
Module de test : test_place
===========================
@auteurs:
    - Kady Merveille MAITOVO
    - annie claudia GACUTI
    
    
Vérifie la création et le comportement de la classe :class:`Place`.
"""

from model.place import Place


def test_identifiant_unique():
    """Cas nominal — L’identifiant de la place doit combiner niveau et numéro."""
    # Given
    place = Place(5, "B", 5.0, 2.0)

    # When
    identifiant = place.identifiant()

    # Then
    assert identifiant == "B5"


def test_place_libre_initialement():
    """Cas nominal — Une nouvelle place est libre par défaut."""
    # Given
    place = Place(1, "A", 5.0, 2.0)

    # Then
    assert place.est_libre() is True


def test_occupation_place():
    """Cas limite — Une place occupée doit être signalée non libre."""
    # Given
    place = Place(1, "A", 5.0, 2.0)
    place.estLibre = False

    # Then
    assert place.est_libre() is False
