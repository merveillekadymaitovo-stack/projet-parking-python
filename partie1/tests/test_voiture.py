# tests/test_voiture.py

import pytest
from model.voiture import Voiture


# ----------------------------------------------------------------------
# TEST 1 : Création d'une voiture
# ----------------------------------------------------------------------

def test_voiture_creation():
    v = Voiture("AA-123-BB", 4.5, 1.8)

    assert v.immatriculation == "AA-123-BB"
    assert v.longueur == 4.5
    assert v.hauteur == 1.8


# ----------------------------------------------------------------------
# TEST 2 : Types et valeurs cohérentes
# ----------------------------------------------------------------------

def test_voiture_valeurs_coherentes():
    v = Voiture("ZZ-999-AA", 3.9, 1.6)

    assert isinstance(v.immatriculation, str)
    assert isinstance(v.longueur, float)
    assert isinstance(v.hauteur, float)

    assert v.longueur > 0
    assert v.hauteur > 0


# ----------------------------------------------------------------------
# TEST 3 : Représentation textuelle
# ----------------------------------------------------------------------

def test_voiture_str():
    v = Voiture("CC-222-DD", 4.2, 1.7)

    rep = str(v)

    assert "CC-222-DD" in rep
    assert "L:4.2m" in rep
    assert "H:1.7m" in rep
