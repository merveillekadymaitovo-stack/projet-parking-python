# tests/test_place.py

import pytest
from model.place import Place
from model.voiture import Voiture


# ----------------------------------------------------------------------
# TEST 1 : Création d'une place
# ----------------------------------------------------------------------

def test_place_creation():
    p = Place("P1", 1, 0, 5.0, 2.0)

    assert p.id == "P1"
    assert p.numero == 1
    assert p.niveau == 0
    assert p.longueur == 5.0
    assert p.hauteur == 2.0
    assert p.est_disponible() is True
    assert p.voiture is None


# ----------------------------------------------------------------------
# TEST 2 : Compatibilité véhicule
# ----------------------------------------------------------------------

def test_place_compatibilite():
    p = Place("P2", 2, 0, 5.0, 2.0)

    voiture_ok = Voiture("CAR-111", 4.5, 1.8)
    voiture_trop_longue = Voiture("CAR-222", 6.0, 1.8)
    voiture_trop_haute = Voiture("CAR-333", 4.5, 2.5)

    assert p.est_compatible(voiture_ok) is True
    assert p.est_compatible(voiture_trop_longue) is False
    assert p.est_compatible(voiture_trop_haute) is False


# ----------------------------------------------------------------------
# TEST 3 : Occupation d'une place
# ----------------------------------------------------------------------

def test_place_occupation():
    p = Place("P3", 3, 0, 5.0, 2.0)
    v = Voiture("CAR-444", 4.0, 1.8)

    p.occuper(v)

    assert p.occupee is True
    assert p.voiture == v
    assert p.est_disponible() is False


# ----------------------------------------------------------------------
# TEST 4 : Double occupation interdite
# ----------------------------------------------------------------------

def test_place_deja_occupee():
    p = Place("P4", 4, 0, 5.0, 2.0)
    v1 = Voiture("CAR-555", 4.0, 1.8)
    v2 = Voiture("CAR-666", 4.0, 1.8)

    p.occuper(v1)

    with pytest.raises(ValueError):
        p.occuper(v2)  # deuxième occupation → doit échouer


# ----------------------------------------------------------------------
# TEST 5 : Libération de la place
# ----------------------------------------------------------------------

def test_place_liberation():
    p = Place("P5", 5, 0, 5.0, 2.0)
    v = Voiture("CAR-777", 4.0, 1.8)

    p.occuper(v)
    assert p.occupee is True

    p.liberer()

    assert p.occupee is False
    assert p.voiture is None
    assert p.est_disponible() is True


# ----------------------------------------------------------------------
# TEST 6 : Représentation textuelle
# ----------------------------------------------------------------------

def test_place_str():
    p = Place("P6", 6, 1, 5.0, 2.0)

    rep = str(p)
    assert "Place(6" in rep
    assert "Niveau:1" in rep
