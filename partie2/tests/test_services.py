import pytest
from model.service import SERVICES_DISPONIBLES

def test_services_existent():
    assert "livraison" in SERVICES_DISPONIBLES
    assert "entretien" in SERVICES_DISPONIBLES
    assert "maintenance" in SERVICES_DISPONIBLES
