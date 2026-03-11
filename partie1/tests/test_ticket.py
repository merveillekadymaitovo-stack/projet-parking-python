# tests/test_ticket.py

import pytest
from model.ticket import Ticket
from model.service import SERVICES_DISPONIBLES


# ----------------------------------------------------------------------
# TEST 1 : Création d'un ticket simple
# ----------------------------------------------------------------------

def test_ticket_creation():
    t = Ticket(type_client="visiteur", mode_paiement="CB", immatriculation="AA-123-BB")

    assert t.type_client == "visiteur"
    assert t.mode_paiement == "CB"
    assert t.immatriculation == "AA-123-BB"

    # Un numéro doit être généré automatiquement
    assert t.numero.startswith("TK")
    assert isinstance(t.numero, str)

    # La date doit être définie automatiquement
    assert t.date_heure is not None


# ----------------------------------------------------------------------
# TEST 2 : Modification immatriculation
# ----------------------------------------------------------------------

def test_ticket_set_immatriculation():
    t = Ticket("visiteur", "CB")

    t.immatriculation = "ZZ-999-AA"
    assert t.immatriculation == "ZZ-999-AA"


# ----------------------------------------------------------------------
# TEST 3 : Ajout de services au ticket
# ----------------------------------------------------------------------

def test_ticket_ajout_services():
    t = Ticket("visiteur", "especes", "AB-111-CD")

    service = SERVICES_DISPONIBLES["livraison"]
    t.ajouter_service(service)

    assert len(t.services) == 1
    assert t.services[0].code == "LIV"


# ----------------------------------------------------------------------
# TEST 4 : Plusieurs services ajoutés
# ----------------------------------------------------------------------

def test_ticket_plusieurs_services():
    t = Ticket("abonne", "CB", "CAR-123")

    t.ajouter_service(SERVICES_DISPONIBLES["entretien"])
    t.ajouter_service(SERVICES_DISPONIBLES["maintenance"])

    assert len(t.services) == 2
    assert t.services[0].code == "ENT"
    assert t.services[1].code == "MAIN"


# ----------------------------------------------------------------------
# TEST 5 : Liaison à une place (place_id)
# ----------------------------------------------------------------------

def test_ticket_affecter_place():
    t = Ticket("visiteur", "CB", "CAR-555")

    t.place_id = "P17"
    assert t.place_id == "P17"


# ----------------------------------------------------------------------
# TEST 6 : Représentation textuelle
# ----------------------------------------------------------------------

def test_ticket_str_representation():
    t = Ticket("visiteur", "CB", "CAR-777")
    t.place_id = "P3"

    rep = str(t)
    assert "Ticket" in rep
    assert "Place:P3" in rep
