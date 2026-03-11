import pytest
from model.abonnement import Abonnement

def test_abonnement_creation():
    ab = Abonnement("ABN001", "standard")
    assert ab.numero == "ABN001"
    assert ab.type_abonnement == "standard"

def test_services_supplementaires():
    ab = Abonnement("ABN002", "premium")
    ab.ajouter_service_supplementaire("livraison")
    assert len(ab.services_supplementaires) == 1

def test_retrait_service():
    ab = Abonnement("ABN003", "premium")
    ab.ajouter_service_supplementaire("livraison")
    ab.retirer_service_supplementaire("livraison")
    assert len(ab.services_supplementaires) == 0
