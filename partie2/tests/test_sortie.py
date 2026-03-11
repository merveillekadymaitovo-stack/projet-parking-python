import pytest
from model.parking import Parking
from model.place import Place

def test_liberation_place():
    parking = Parking()
    p = Place("P1", 1, 0, 5.0, 2.0)
    parking.ajouter_place(p)
    p._occupee = True
    assert parking.liberer_place("P1")
