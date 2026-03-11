# tests/test_contrat.py

import pytest
from model.contrat import Contrat
from model.service import Service, SERVICES_DISPONIBLES


def test_contrat_creation_simple():
    """Test de base : création d'un contrat sans services inclus."""
    c = Contrat("CTR001", "standard")

    assert c.id == "CTR001"
    assert c.type_contrat == "standard"
    assert isinstance(c.services_inclus, list)
    assert len(c.services_inclus) == 0


def test_contrat_avec_services_inclus():
    """Test qu'un contrat accepte des services inclus dès l'initialisation."""
    s1 = SERVICES_DISPONIBLES["entretien"]
    s2 = SERVICES_DISPONIBLES["livraison"]

    c = Contrat("CTR002", "premium", services_inclus=[s1, s2])

    assert len(c.services_inclus) == 2
    assert s1 in c.services_inclus
    assert s2 in c.services_inclus


def test_ajout_service_inclus():
    """Test de l’ajout d’un service à un contrat."""
    contrat = Contrat("CTR003", "premium")

    service = SERVICES_DISPONIBLES["maintenance"]
    contrat.ajouter_service(service)

    assert len(contrat.services_inclus) == 1
    assert contrat.services_inclus[0] == service


def test_pas_de_doublons_service():
    """L'ajout du même service deux fois ne doit pas créer de doublon."""
    s = SERVICES_DISPONIBLES["entretien"]

    contrat = Contrat("CTR004", "premium")

    contrat.ajouter_service(s)
    contrat.ajouter_service(s)   # seconde tentative

    assert len(contrat.services_inclus) == 1  # pas de doublon
    assert contrat.services_inclus[0].code == "ENT"


def test_contrat_repr():
    """Vérifie la représentation textuelle du contrat."""
    c = Contrat("CTR005", "vip")

    rep = str(c)

    assert "CTR005" in rep
    assert "vip" in rep
