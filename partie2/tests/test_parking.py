import pytest
from model.parking import Parking
from model.voiture import Voiture

def test_initialisation_places():
    parking = Parking("Test")
    parking.initialiser_places_defaut()
    assert parking.nb_places_totales > 0
    assert parking.nb_places_disponibles == parking.nb_places_totales

def test_affecter_place():
    parking = Parking("Test")
    parking.initialiser_places_defaut()
    v = Voiture("AA", 4.5, 1.8)
    place = parking.affecter_place(v)
    assert place is not None
