import pytest
from model.teleporteur import Teleporteur
from model.place import Place
from model.voiture import Voiture

def test_teleportation():
    t = Teleporteur()
    p = Place("P1", 1, 0, 5.0, 2.0)
    v = Voiture("AA", 4.5, 1.8)
    msg = t.teleporter_voiture(v, p)
    assert p.occupee
