import pytest
from model.place import Place
from model.voiture import Voiture

def test_place_disponible_par_defaut():
    p = Place("P1", 1, 0, 5.0, 2.0)
    assert p.est_disponible()

def test_place_compatible():
    p = Place("P1", 1, 0, 5.0, 2.0)
    v = Voiture("AA", 4.5, 1.8)
    assert p.est_compatible(v)

def test_place_incompatible():
    p = Place("P1", 1, 0, 4.0, 1.5)
    v = Voiture("AA", 5.0, 2.0)
    assert not p.est_compatible(v)

def test_occuper_liberer_place():
    p = Place("P1", 1, 0, 5.0, 2.0)
    v = Voiture("AA", 4.5, 1.8)
    p.occuper(v)
    assert not p.est_disponible()
    p.liberer()
    assert p.est_disponible()
