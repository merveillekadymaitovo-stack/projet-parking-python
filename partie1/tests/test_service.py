# tests/test_service.py

import pytest
from model.service import Service, SERVICES_DISPONIBLES


# ----------------------------------------------------------------------
# TEST 1 : Création d'un service
# ----------------------------------------------------------------------

def test_service_creation():
    s = Service("CODE1", "TestService", "Description du service", 12.5)

    assert s.code == "CODE1"
    assert s.nom == "TestService"
    assert s.description == "Description du service"
    assert s.tarif == 12.5
    assert "TestService" in str(s)


# ----------------------------------------------------------------------
# TEST 2 : Catalogue de services prédéfinis
# ----------------------------------------------------------------------

def test_services_disponibles_existence():
    """Le catalogue doit contenir les 3 services prédéfinis."""
    assert "livraison" in SERVICES_DISPONIBLES
    assert "entretien" in SERVICES_DISPONIBLES
    assert "maintenance" in SERVICES_DISPONIBLES


def test_services_disponibles_integrite():
    """Chaque entrée doit être une instance de Service."""
    for key, service in SERVICES_DISPONIBLES.items():
        assert isinstance(service, Service)


# ----------------------------------------------------------------------
# TEST 3 : Vérification des informations des services prédéfinis
# ----------------------------------------------------------------------

def test_service_livraison():
    s = SERVICES_DISPONIBLES["livraison"]

    assert s.code == "LIV"
    assert s.nom == "Livraison"
    assert s.tarif == 15.0
    assert "Livraison" in str(s)


def test_service_entretien():
    s = SERVICES_DISPONIBLES["entretien"]

    assert s.code == "ENT"
    assert s.nom == "Entretien"
    assert s.tarif == 50.0


def test_service_maintenance():
    s = SERVICES_DISPONIBLES["maintenance"]

    assert s.code == "MAIN"
    assert s.nom == "Maintenance"
    assert s.tarif == 80.0
