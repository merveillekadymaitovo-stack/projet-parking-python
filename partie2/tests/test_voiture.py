import pytest
from model.voiture import Voiture

def test_voiture_creation():
    v = Voiture("AA-123-BB", 4.5, 1.8)
    assert v.immatriculation == "AA-123-BB"
    assert v.longueur == 4.5
    assert v.hauteur == 1.8

def test_voiture_str():
    v = Voiture("AA-123-BB", 4.5, 1.8)
    assert "AA-123-BB" in str(v)
