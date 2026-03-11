# tests/test_parking.py

import pytest
import os
from model.parking import Parking
from model.place import Place
from model.voiture import Voiture


# ----------------------------------------------------------------------
# FIXTURE PARKING BASIQUE
# ----------------------------------------------------------------------

@pytest.fixture
def parking():
    p = Parking("TEST-PARKING")
    p.ajouter_place(Place("P1", 1, 0, 5.0, 2.0))
    p.ajouter_place(Place("P2", 2, 0, 5.0, 2.0))
    return p


# ----------------------------------------------------------------------
# TEST 1 : AJOUT & NOMBRE DE PLACES
# ----------------------------------------------------------------------

def test_ajout_places(parking):
    assert parking.nb_places_totales == 2
    assert parking.nb_places_disponibles == 2


# ----------------------------------------------------------------------
# TEST 2 : PARKING PLEIN
# ----------------------------------------------------------------------

def test_parking_plein(parking):
    # On occupe toutes les places
    v1 = Voiture("AAA-111", 4.0, 1.7)
    v2 = Voiture("BBB-222", 4.0, 1.7)

    parking.garer_voiture(v1, parking.places[0])
    parking.garer_voiture(v2, parking.places[1])

    assert parking.est_plein() is True
    assert parking.nb_places_disponibles == 0


# ----------------------------------------------------------------------
# TEST 3 : AFFECTER UNE PLACE COMPATIBLE
# ----------------------------------------------------------------------

def test_affecter_place(parking):
    voiture = Voiture("CAR-123", 4.5, 1.8)

    place = parking.affecter_place(voiture)

    assert place is not None
    assert place.id == "P1"
    # place.supporte la voiture → test prop
    assert place.est_compatible(voiture)
    # Garer explicitement voiture
    parking.garer_voiture(voiture, place)

    assert place.occupee is True
    assert parking.nb_places_disponibles == 1


# ----------------------------------------------------------------------
# TEST 4 : AUCUNE PLACE COMPATIBLE
# ----------------------------------------------------------------------

def test_affecter_place_incompatible(parking):
    # Voiture trop grande
    voiture = Voiture("BIG-999", 10.0, 3.0)

    place = parking.affecter_place(voiture)

    assert place is None


# ----------------------------------------------------------------------
# TEST 5 : LIBÉRER UNE PLACE
# ----------------------------------------------------------------------

def test_liberer_place(parking):
    voiture = Voiture("CAR-555", 4.0, 1.8)

    place = parking.places[0]
    parking.garer_voiture(voiture, place)

    assert place.occupee is True

    # libération
    parking.liberer_place(place.id)

    assert place.occupee is False
    assert parking.nb_places_disponibles == 2


# ----------------------------------------------------------------------
# TEST 6 : RECHERCHE PAR ID
# ----------------------------------------------------------------------

def test_trouver_place_par_id(parking):
    p = parking.trouver_place_par_id("P2")

    assert p is not None
    assert p.numero == 2

    assert parking.trouver_place_par_id("XXX") is None


# ----------------------------------------------------------------------
# BONUS : TEST 7 — SAUVEGARDE & CHARGEMENT
# ----------------------------------------------------------------------

def test_sauvegarde_etat_et_chargement(tmp_path):
    # Parking initial
    p = Parking("SAVE-PARK")
    p.ajouter_place(Place("P1", 1, 0, 5.0, 2.0))
    p.ajouter_place(Place("P2", 2, 0, 5.0, 2.0))

    # Occuper une place
    v = Voiture("CAR-777", 4.0, 1.8)
    p.garer_voiture(v, p.places[0])

    # Chemin fichier
    fichier = tmp_path / "state.json"

    # Sauvegarde
    p.sauvegarder_etat(fichier)

    # Nouveau parking pour test du chargement
    p2 = Parking("EMPTY")
    ok = p2.charger_etat(fichier)

    assert ok is True
    assert p2.nb_places_totales == 2
    assert p2.nb_places_disponibles == 1

    # Vérification place occupée
    place_loaded = p2.trouver_place_par_id("P1")
    assert place_loaded.occupee is True
    assert place_loaded.voiture.immatriculation == "CAR-777"
