import pytest
from model.ticket import Ticket


def test_ticket_creation():
    t = Ticket("visiteur", "CB", "AA-123", [])
    assert t.type_client == "visiteur"
    assert t.mode_paiement == "CB"
    assert t.immatriculation == "AA-123"

def test_ticket_services():
    t = Ticket("visiteur", "CB")
    t.ajouter_service("livraison")
    assert "livraison" in t.services
